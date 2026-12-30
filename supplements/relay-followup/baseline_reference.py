"""Degree-preserving modular spiking relay comparison. Standard library only."""
from __future__ import annotations
import argparse
import csv
import json
import math
from pathlib import Path
import random
from collections import Counter
from statistics import mean

N = 96
M = 24
E = 18
SEEDS = (1729, 2718, 31415, 57721, 65537, 90125)
STEPS = 72
TRAIN = 12
TEST = 16
EXC_WEIGHT = 0.52
INH_WEIGHT = -0.80
CONDITIONS = ("intact", "target2", "random2", "target4", "random4", "edge6", "no_relay")

def is_exc(i):
    return i % M < E

def graph_base():
    edges = set()
    for m in range(4):
        b = m * M
        for j in range(E):
            for offset in (1, 2, 4):
                edges.add((b + j, b + (j + offset) % E))
            edges.add((b + j, b + E + j // 3))
        for j in range(6):
            for off in range(6):
                edges.add((b + E + j, b + (3 * j + off) % E))
    for a in range(2):
        for j in range(E):
            edges.add((a * M + j, 2 * M + a * 9 + j % 9))
    for j in range(E):
        edges.add((2 * M + j, 3 * M + j))
    return edges

def signature(edges):
    indeg, outdeg, blocks = Counter(), Counter(), Counter()
    for a, b in edges:
        sign = int(is_exc(a))
        indeg[b, sign] += 1
        outdeg[a, sign] += 1
        blocks[a // M, b // M, sign] += 1
    return indeg, outdeg, blocks

def bridge_edges(g):
    return sorted((a, b) for a, b in g if a // M == 2 and b // M == 3)

def concentrate(g, seed):
    """Swap C→D and C→C edge targets within a source subgroup, preserving all signed degrees."""
    out = set(g)
    rng = random.Random(seed)
    allocations = []
    for group in (tuple(range(48, 57)), tuple(range(57, 66))):
        order = list(group); rng.shuffle(order)
        recipients, donors = order[:3], order[3:]
        for donor, recipient in zip(donors, recipients * 2):
            d_edge = next(x for x in bridge_edges(out) if x[0] == donor)
            destination = d_edge[1]
            candidates = sorted(x for x in out if x[0] == recipient and x[1] // M == 2 and x[1] != donor and (donor, x[1]) not in out)
            if not candidates or (recipient, destination) in out:
                raise ValueError("Unable to realize fixed constrained swap; report feasibility failure")
            old = rng.choice(candidates)
            out.remove(d_edge); out.remove(old)
            out.add((recipient, destination)); out.add((donor, old[1]))
        allocations.append(recipients)
    assert len(out) == len(g) and signature(out) == signature(g)
    assert all(a != b for a, b in out)
    return out, allocations

def adjacency(g):
    adj = [[] for _ in range(N)]
    for a, b in sorted(g):
        adj[a].append((b, EXC_WEIGHT if is_exc(a) else INH_WEIGHT))
    return adj

def relay_counts(g):
    return Counter(a for a, _ in bridge_edges(g))

def silence_set(g, seed, k, mode):
    rng = random.Random(seed + 19)
    degree = relay_counts(g)
    chosen = []
    for group in (list(range(48, 57)), list(range(57, 66))):
        rng.shuffle(group)
        if mode == "target":
            group.sort(key=lambda n: -degree[n])
        chosen.extend(group[:k // 2])
    return frozenset(chosen)

def remove_edges(g, seed, n):
    edges = bridge_edges(g)
    if n == 18:
        return g - set(edges)
    rng = random.Random(seed + 41)
    selected = []
    for group in (range(48, 57), range(57, 66)):
        choices = [e for e in edges if e[0] in group]
        rng.shuffle(choices)
        selected.extend(choices[:n // 2])
    return g - set(selected)

def trial_noise(trial_seed):
    rng = random.Random(trial_seed)
    jitter = rng.choice((-2, -1, 0, 1, 2))
    return jitter, [[rng.uniform(-0.035, 0.035) for _ in range(N)] for _ in range(STEPS)]

def simulate(adj, label, noise, silent=frozenset()):
    jitter, drive_noise = noise
    v = [0.0] * N
    pending = [0.0] * N
    refractory = [0] * N
    counts = [0] * N
    source = label * M
    for t in range(STEPS):
        arriving = pending
        pending = [0.0] * N
        firing = []
        stimulus = (10 + jitter <= t < 18 + jitter or 30 + jitter <= t < 38 + jitter)
        for i in range(N):
            if i in silent:
                continue
            if refractory[i]:
                refractory[i] -= 1
                continue
            current = 0.09 + drive_noise[t][i] + arriving[i]
            if stimulus and source <= i < source + E:
                current += 1.05
            v[i] = max(-1.5, 0.82 * v[i] + current)
            if v[i] >= 1:
                v[i] = 0.0
                refractory[i] = 2
                counts[i] += 1
                firing.append(i)
        for i in firing:
            for j, w in adj[i]:
                if j not in silent:
                    pending[j] += w
    return tuple(counts[72:90]), sum(counts), sum(counts[72:90])

def fit_centroids(rows, labels):
    return tuple(tuple(mean(x[j] for x, y in zip(rows, labels) if y == c) for j in range(len(rows[0]))) for c in sorted(set(labels)))

def classify(x, cents):
    ds = [sum((a-b)**2 for a,b in zip(x,c)) for c in cents]
    return min(range(len(ds)), key=lambda i: ds[i]), ds

def balanced(rows):
    return mean(mean(int(pred == label) for actual, pred in rows if actual == label) for label in sorted({a for a,_ in rows}))

def example(seed, index, train):
    # Common noise across labels and all matched conditions; train/test seed banks disjoint.
    return trial_noise(seed * 100000 + (0 if train else 1000) + index)

def run_neuron():
    results, episodes, graph_rows = [], [], []
    base = graph_base()
    for seed in SEEDS:
        concentrated, _ = concentrate(base, seed)
        for name, g in (("distributed", base), ("concentrated", concentrated)):
            deg = relay_counts(g)
            for i in range(48,66):
                graph_rows.append({"seed":seed,"topology":name,"relay_id":i,"bridge_out":deg[i]})
            adj = adjacency(g)
            training, labels = [], []
            for label in range(2):
                for i in range(TRAIN):
                    x,_,_ = simulate(adj, label, example(seed,i,True))
                    training.append(x); labels.append(label)
            cents = fit_centroids(training, labels)
            rnd = random.Random(seed+88); shuffled = labels[:]; rnd.shuffle(shuffled)
            shuffled_cents = fit_centroids(training, shuffled)
            for condition in CONDITIONS + ("shuffled_labels",):
                silent = frozenset(); g_eval = g
                if condition.startswith(("target","random")):
                    mode, k = condition[:-1], int(condition[-1])
                    silent = silence_set(g, seed, k, mode)
                elif condition == "edge6":
                    g_eval = remove_edges(g, seed, 6)
                elif condition == "no_relay":
                    g_eval = remove_edges(g, seed, 18)
                test_adj = adjacency(g_eval)
                lost = sum(a in silent or b in silent or (a,b) not in g_eval for a,b in bridge_edges(g))
                chosen = shuffled_cents if condition == "shuffled_labels" else cents
                outcomes, activity, readout, margins = [], [], [], []
                for label in range(2):
                    for i in range(TEST):
                        x, spikes, d_spikes = simulate(test_adj,label,example(seed,i,False),silent)
                        pred, ds = classify(x,chosen)
                        margin = ds[1-label]-ds[label]
                        outcomes.append((label,pred));activity.append(spikes);readout.append(d_spikes);margins.append(margin)
                        episodes.append(dict(seed=seed,topology=name,condition=condition,trial=i,label=label,prediction=pred,total_spikes=spikes,readout_spikes=d_spikes,correct_margin=margin,**{f"d{j}":x[j] for j in range(E)}))
                results.append(dict(seed=seed,topology=name,condition=condition,accuracy=balanced(outcomes),correct=sum(a==p for a,p in outcomes),trials=len(outcomes),lost_bridge_edges=lost,silenced=";".join(map(str,sorted(silent))),mean_total_spikes=mean(activity),mean_readout_spikes=mean(readout),mean_correct_margin=mean(margins)))
    return results, episodes, graph_rows

def summarize(rows):
    by = {(r["seed"],r["topology"],r["condition"]):r["accuracy"] for r in rows}
    paired = []
    for s in SEEDS:
        d,c = [by[s,k,"intact"] for k in ("distributed","concentrated")]
        loss = lambda k,cnd: by[s,k,"intact"]-by[s,k,cnd]
        target = loss("concentrated","target2")-loss("distributed","target2")
        interaction=target-(loss("concentrated","random2")-loss("distributed","random2"))
        paired.append(dict(seed=s,intact_distributed=d,intact_concentrated=c,gated=(d>=.70 and c>=.70 and abs(d-c)<=.10),target_loss_difference=target,target_random_interaction=interaction,edge6_loss_difference=loss("concentrated","edge6")-loss("distributed","edge6")))
    gate = [p for p in paired if p["gated"]]
    return dict(seeds=list(SEEDS),paired=paired,gate_passed=len(gate),gate_required=4,all_seed_mean_target_loss_difference=mean(p["target_loss_difference"] for p in paired),all_seed_mean_interaction=mean(p["target_random_interaction"] for p in paired),gated_mean_target_loss_difference=mean(p["target_loss_difference"] for p in gate) if gate else None,gated_mean_interaction=mean(p["target_random_interaction"] for p in gate) if gate else None,interpretation="baseline gate failed; no robustness conclusion" if len(gate)<4 else "descriptive paired synthetic effects only; inspect controls and direction")

def fx_events(label, seed):
    rng=random.Random(seed)
    return tuple(tuple((label-1)*0.70 + rng.gauss(0,0.9) if j<3 else rng.gauss(0,0.9) for j in range(6)) for _ in range(24))

def fx_summary(events, missing=()):
    return tuple(0.0 if j in missing else mean(row[j] for row in events) for j in range(6))

def run_fx():
    train=[]; labels=[]; rows=[]
    for label in range(3):
        for i in range(24):
            train.append(fx_summary(fx_events(label,70000+label*1000+i)));labels.append(label)
    cents=fit_centroids(train,labels)
    for label in range(3):
        for i in range(32):
            ev=fx_events(label,90000+label*1000+i)
            rnd=random.Random(80000+i)
            random_mask=tuple(sorted(rnd.sample(range(6),3)))
            for condition,missing in (("intact",()),("signal_out",(0,1,2)),("background_out",(3,4,5)),("random_out",random_mask)):
                x=fx_summary(ev,missing); pred,_=classify(x,cents)
                rows.append(dict(label=label,episode=i,condition=condition,missing=";".join(map(str,missing)),prediction=pred,**{f"ch{j}":x[j] for j in range(6)}))
    summary=[]
    for name in ("intact","signal_out","background_out","random_out"):
        selected=[(r["label"],r["prediction"]) for r in rows if r["condition"]==name]
        summary.append(dict(condition=name,accuracy=balanced(selected),correct=sum(a==b for a,b in selected),episodes=len(selected),chance=1/3))
    return summary, rows

def write_csv(path, rows):
    with path.open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader();writer.writerows(rows)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=Path("results"))
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    rows,episodes,graph=run_neuron()
    fx,fxrows=run_fx()
    for name, data in (("neuron_conditions",rows),("neuron_episodes",episodes),("bridge_endpoints",graph),("sensor_conditions",fx),("sensor_episodes",fxrows)):
        write_csv(args.out/(name+".csv"),data)
    summary=summarize(rows);summary["sensor"]=fx
    (args.out/"summary.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2))
if __name__=="__main__":
    main()
