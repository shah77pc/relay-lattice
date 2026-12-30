"""Prospective intact calibration and independent fixed relay robustness cohort."""
import argparse, csv, hashlib, json, random
from pathlib import Path
from statistics import mean
import baseline_reference as b

PILOT = (1259, 2027, 4211, 7919)
HELD = (10037, 12011, 14009, 16001, 18013, 20011, 22003, 24001)
WIDTHS = (3,4,5,6)
PILOT_MIN, HELD_MIN = 3,6
SHUFFLES=32
BASELINE_SHA="c820ec73721ea9a81d219f12015ca6ba4af9dfb88f3b5d733aa5dfbfea0a2609"

def gate(d,c): return d>=.80 and c>=.80 and abs(d-c)<=.10

def concentrate_width(g, seed, width):
    if width not in WIDTHS: raise ValueError("unknown width")
    rng=random.Random(seed)
    out=set(g)
    for group in (list(range(48,57)),list(range(57,66))):
        rng.shuffle(group)
        recipients, donors=group[:width],group[width:]
        # Search only graph-legal assignments to realize the predeclared balanced quotas.
        # This is outcome-blind and bounded by at most six donor edges per subgroup.
        quota={r:sum(recipients[i%width]==r for i in range(len(donors))) for r in recipients}
        def swaps(index, current, remaining):
            if index==len(donors): return current
            donor=donors[index]
            d_edge=next(x for x in b.bridge_edges(current) if x[0]==donor)
            destination=d_edge[1]
            for recipient in recipients:
                if remaining[recipient]==0 or (recipient,destination) in current: continue
                options=sorted(x for x in current if x[0]==recipient and x[1]//b.M==2 and x[1]!=donor and (donor,x[1]) not in current)
                for old in options:
                    nxt=current-{d_edge,old}|{(recipient,destination),(donor,old[1])}
                    q=remaining.copy();q[recipient]-=1
                    result=swaps(index+1,nxt,q)
                    if result is not None:return result
            return None
        result=swaps(0,out,quota)
        if result is None: raise ValueError("constrained graph generation failed")
        out=result
    if len(out)!=len(g) or b.signature(out)!=b.signature(g) or any(a==c for a,c in out):
        raise ValueError("graph invariant failure")
    return out

def cached_noises(seed):
    return ([b.example(seed,i,True) for i in range(b.TRAIN)], [b.example(seed,i,False) for i in range(b.TEST)])

def features(g,noises,silent=frozenset()):
    adj=b.adjacency(g); out=[];labels=[];spike=[];dspike=[]
    for label in range(2):
        for noise in noises:
            x,s,d=b.simulate(adj,label,noise,silent)
            out.append(x);labels.append(label);spike.append(s);dspike.append(d)
    return out,labels,spike,dspike

def predict(features,labels,cents):
    pred=[];margin=[]
    for x,y in zip(features,labels):
        p,ds=b.classify(x,cents)
        pred.append(p);margin.append(ds[1-y]-ds[y])
    return b.balanced(list(zip(labels,pred))),pred,margin

def fit_eval(g,train_noise,test_noise):
    tr,lab,_,_=features(g,train_noise)
    te,y,sp,ds=features(g,test_noise)
    c=b.fit_centroids(tr,lab)
    acc,pr,ma=predict(te,y,c)
    return dict(tr=tr,lab=lab,te=te,y=y,sp=sp,ds=ds,c=c,acc=acc,pr=pr,ma=ma)

def pilot():
    rows=[]
    base=b.graph_base()
    for seed in PILOT:
        train_noise,test_noise=cached_noises(seed)
        d=fit_eval(base,train_noise,test_noise)["acc"]
        for width in WIDTHS:
            c=fit_eval(concentrate_width(base,seed,width),train_noise,test_noise)["acc"]
            rows.append(dict(seed=seed,width=width,distributed_accuracy=d,concentrated_accuracy=c,gap=abs(d-c),gate=gate(d,c)))
    return rows

def choose(rows):
    counts={w:sum(r["gate"] for r in rows if r["width"]==w) for w in WIDTHS}
    qualifying=[w for w in WIDTHS if counts[w]>=PILOT_MIN]
    return dict(selected_width=min(qualifying) if qualifying else max(WIDTHS),pilot_gate_passed=bool(qualifying),pilot_counts=counts,pilot_min=PILOT_MIN,rule="strongest concentration with >=3/4 pilot intact pairs matched; width6 exploratory fallback")

def heldout(width):
    rows=[];episodes=[];bridges=[];shuffle_rows=[]
    base=b.graph_base()
    for seed in HELD:
        train_noise,test_noise=cached_noises(seed)
        for topology,g in (("distributed",base),("concentrated",concentrate_width(base,seed,width))):
            for i in range(48,66): bridges.append(dict(seed=seed,topology=topology,relay_id=i,bridge_out=b.relay_counts(g)[i]))
            initial=fit_eval(g,train_noise,test_noise)
            for cond in b.CONDITIONS:
                silent=frozenset();g_eval=g
                if cond.startswith(("target","random")): silent=b.silence_set(g,seed,int(cond[-1]),cond[:-1])
                elif cond=="edge6": g_eval=b.remove_edges(g,seed,6)
                elif cond=="no_relay": g_eval=b.remove_edges(g,seed,18)
                lost=sum(a in silent or c in silent or (a,c) not in g_eval for a,c in b.bridge_edges(g))
                if cond=="intact": x,y,sp,ds,acc,pr,ma=(initial[k] for k in ("te","y","sp","ds","acc","pr","ma"))
                else:
                    x,y,sp,ds=features(g_eval,test_noise,silent)
                    acc,pr,ma=predict(x,y,initial["c"])
                rows.append(dict(seed=seed,topology=topology,condition=cond,accuracy=acc,correct=sum(a==c for a,c in zip(y,pr)),trials=len(y),lost_bridge_edges=lost,silenced=";".join(map(str,sorted(silent))),mean_total_spikes=mean(sp),mean_readout_spikes=mean(ds),mean_correct_margin=mean(ma)))
                for i,(xx,yy,pp,ss,dd,mm) in enumerate(zip(x,y,pr,sp,ds,ma)):
                    episodes.append(dict(seed=seed,topology=topology,condition=cond,trial=i%b.TEST,label=yy,prediction=pp,total_spikes=ss,readout_spikes=dd,correct_margin=mm,**{f"d{j}":xx[j] for j in range(b.E)}))
            for i in range(SHUFFLES):
                labels=initial["lab"][:]
                random.Random(seed*10000+700+i).shuffle(labels)
                cents=b.fit_centroids(initial["tr"],labels)
                acc,pr,_=predict(initial["te"],initial["y"],cents)
                shuffle_rows.append(dict(seed=seed,topology=topology,permutation=i,accuracy=acc,correct=sum(a==c for a,c in zip(initial["y"],pr)),trials=len(pr)))
    return rows,episodes,bridges,shuffle_rows

def summarize(rows,selection,shuffle_rows):
    by={(r["seed"],r["topology"],r["condition"]): r["accuracy"] for r in rows}
    pairs=[]
    for seed in HELD:
        d,c=[by[seed,t,"intact"] for t in ("distributed","concentrated")]
        loss=lambda t,cond: by[seed,t,"intact"]-by[seed,t,cond]
        td=loss("concentrated","target2")-loss("distributed","target2")
        pairs.append(dict(seed=seed,distributed_accuracy=d,concentrated_accuracy=c,gate=gate(d,c),target_loss_difference=td,target_random_interaction=td-(loss("concentrated","random2")-loss("distributed","random2")),edge6_loss_difference=loss("concentrated","edge6")-loss("distributed","edge6")))
    eligible=[x for x in pairs if x["gate"]]
    sh={}
    for t in ("distributed","concentrated"):
        values=[r["accuracy"] for r in shuffle_rows if r["topology"]==t]
        sh[t]=dict(n=len(values),mean=mean(values),minimum=min(values),maximum=max(values),above_chance=sum(x>.5 for x in values))
    return dict(selection=selection,heldout_seeds=list(HELD),pairs=pairs,gate_passed=len(eligible),gate_required=HELD_MIN,matched_cohort=selection["pilot_gate_passed"] and len(eligible)>=HELD_MIN,all_mean_target=mean(p["target_loss_difference"] for p in pairs),all_mean_interaction=mean(p["target_random_interaction"] for p in pairs),matched_mean_target=mean(p["target_loss_difference"] for p in eligible) if eligible else None,matched_mean_interaction=mean(p["target_random_interaction"] for p in eligible) if eligible else None,shuffle=sh)

def json_write(path,obj): path.write_text(json.dumps(obj,indent=2,sort_keys=True)+"\n",encoding="utf-8")
def csv_read(path):
    with path.open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f))
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("stage",choices=("pilot","heldout"))
    ap.add_argument("--out",type=Path,default=Path("results"))
    args=ap.parse_args();out=args.out
    if hashlib.sha256(Path(b.__file__).read_bytes()).hexdigest()!=BASELINE_SHA: raise SystemExit("reference source mismatch")
    out.mkdir(parents=True,exist_ok=True)
    if args.stage=="pilot":
        if (out/"calibration.json").exists(): raise SystemExit("calibration exists; use a fresh output directory")
        rows=pilot();selection=choose(rows)
        b.write_csv(out/"pilot_intact.csv",rows)
        selection.update(pilot_seeds=list(PILOT),heldout_seeds=list(HELD),source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),protocol_sha256=hashlib.sha256(Path(__file__).with_name("PROTOCOL.md").read_bytes()).hexdigest(),pilot_table_sha256=hashlib.sha256((out/"pilot_intact.csv").read_bytes()).hexdigest())
        json_write(out/"calibration.json",selection);print(json.dumps(selection,indent=2))
    else:
        if (out/"summary.json").exists(): raise SystemExit("held-out outputs already exist; use a fresh calibration")
        selection=json.loads((out/"calibration.json").read_text())
        if selection["source_sha256"]!=hashlib.sha256(Path(__file__).read_bytes()).hexdigest() or selection["protocol_sha256"]!=hashlib.sha256(Path(__file__).with_name("PROTOCOL.md").read_bytes()).hexdigest() or selection["pilot_table_sha256"]!=hashlib.sha256((out/"pilot_intact.csv").read_bytes()).hexdigest(): raise SystemExit("calibration/source hash mismatch")
        pilot_rows=csv_read(out/"pilot_intact.csv")
        for r in pilot_rows:
            r["width"]=int(r["width"]);r["gate"]=r["gate"]=="True"
        expected=choose(pilot_rows)
        if any(selection[k]!=v for k,v in expected.items() if k!="pilot_counts") or {int(k):v for k,v in selection["pilot_counts"].items()}!=expected["pilot_counts"]: raise SystemExit("calibration selection mismatch")
        rows,episodes,bridges,shuffle_rows=heldout(selection["selected_width"])
        for name,data in (("neuron_conditions",rows),("neuron_episodes",episodes),("bridge_endpoints",bridges),("label_shuffles",shuffle_rows)):
            b.write_csv(out/(name+".csv"),data)
        fx,fxrows=b.run_fx()
        b.write_csv(out/"sensor_conditions.csv",fx);b.write_csv(out/"sensor_episodes.csv",fxrows)
        summary=summarize(rows,selection,shuffle_rows);summary["sensor"]=fx
        json_write(out/"summary.json",summary);print(json.dumps(summary,indent=2))
if __name__=="__main__": main()
