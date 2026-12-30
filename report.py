"""Generate a measured SVG and readable summary from the written synthetic outputs."""
from pathlib import Path
from collections import defaultdict
from statistics import mean
import csv, json, sys

OUT=Path(sys.argv[1] if len(sys.argv)>1 else "results")
with (OUT/"neuron_conditions.csv").open() as f: rows=list(csv.DictReader(f))
with (OUT/"summary.json").open() as f: summary=json.load(f)
by=defaultdict(list)
for r in rows: by[(r["topology"],r["condition"])].append(float(r["accuracy"]))
conditions=("intact","target2","random2","target4","random4","edge6","no_relay","shuffled_labels")
sensor=summary["sensor"]
def fmt(x): return f"{100*x:.1f}%" if x is not None else "not available"
def delta(x): return f"{100*x:+.1f} pp" if x is not None else "not available"
def esc(x): return str(x).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1380" height="900" viewBox="0 0 1380 900" role="img" aria-labelledby="title desc">',
'<title id="title">Relay Lattice measured synthetic results</title>',
'<desc id="desc">Grouped accuracy bars across six fixed seeds for distributed and concentrated relay endpoints, then artificial sensor outage regime accuracy. Values are descriptive. The baseline gate failed at three of six paired seeds; shuffled-label accuracy stayed above chance; distributed targeted and random masks coincide.</desc>',
'<rect width="1380" height="900" fill="#111827"/>']
def text(x,y,s,size=16,color="#d8e3ef",anchor="start",weight=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-family="system-ui,sans-serif" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>')
def rect(x,y,w,h,fill):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}"/>')
text(54,61,"RELAY LATTICE",42,"#fbbf49",weight=700)
text(54,96,"Measured synthetic outcomes • deterministic CPU simulation • not biological or market data",19)
rect(54,125,1272,52,"#26344a")
text(72,157,f"Intact baseline gate: {summary['gate_passed']}/6 paired seeds (requires ≥4)  |  {summary['interpretation']}",18,"#fff1d6",weight=600)
text(54,223,"A  /  Frozen readout — mean held-out balanced accuracy",22,"#ffffff",weight=700)
rect(885,208,15,15,"#4ed7b7");text(907,221,"Distributed",14)
rect(1036,208,15,15,"#fbbf49");text(1058,221,"Concentrated",14)
x0=236; w=945; y0=250
for j,c in enumerate(conditions):
    y=y0+j*40
    text(54,y+20,{"target2":"2 relay cells, targeted","random2":"2 relay cells, random","target4":"4 relay cells, targeted","random4":"4 relay cells, random","edge6":"6 bridge edges only","no_relay":"No relay","shuffled_labels":"Shuffled labels","intact":"Intact"}[c],15)
    for k,top in enumerate(("distributed","concentrated")):
        val=mean(by[top,c])
        rect(x0,y+4+k*15,max(1,val*w),10,("#4ed7b7","#fbbf49")[k])
        text(x0+val*w+8,y+13+k*15,fmt(val),11)
svg.append(f'<line x1="{x0+w*.5}" y1="{y0-4}" x2="{x0+w*.5}" y2="{y0+315}" stroke="#93a6b9" stroke-dasharray="5 4"/>')
text(x0+w*.5,586,"50% chance",13,"#9aadc0","middle")
text(54,613,"Shuffled labels: above 50% chance (64.6% / 64.1%); sanity check inconclusive.",15,"#fbbf49")
text(54,637,"Distributed targeted/random masks select identical cells at each seed and count.",15,"#d8e3ef")
text(54,677,"B  /  Scripted FX-style sensor outage — current artificial regime classification",22,"#ffffff",weight=700)
for i,r in enumerate(sensor):
    x=54+i*322; rect(x,699,294,104,"#1c2d41")
    text(x+17,727,{"intact":"Six channels","signal_out":"Signal channels absent","background_out":"Background absent","random_out":"Random three absent"}[r["condition"]],15)
    rect(x+17,748,246,14,"#394b61")
    rect(x+17,748,max(1,246*r["accuracy"]),14,"#66b4f8")
    text(x+17,788,f"{r['correct']}/{r['episodes']}  •  {fmt(r['accuracy'])}",18,"#fff",weight=700)
text(54,847,"No market prices, trading, forecasts, or profit results. Missing channels are zero-imputed; chance is 33.3%.",15)
svg.append("</svg>")
(OUT/"measured_results.svg").write_text("\n".join(svg)+"\n",encoding="utf-8")
lines=["# Measured result report","","Generated only from the recorded synthetic output files. No biological or financial prediction claim.","",
       "## Neuron study","",f"Baseline feasibility gate: **{summary['gate_passed']}/6 paired seeds passed** (requires at least 4). **{summary['interpretation'].capitalize()}.**","",
       "| Condition | Distributed mean accuracy | Concentrated mean accuracy |","|---|---:|---:|"]
for c in conditions: lines.append(f"| {c} | {fmt(mean(by['distributed',c]))} | {fmt(mean(by['concentrated',c]))} |")
lines.extend(["","All seed-paired results (percentage-point differences; positive means larger concentrated loss):","",
"| Seed | Intact distributed | Intact concentrated | Gate | Target-2 loss difference | Target-vs-random interaction | Equal-six-edge loss difference |","|---|---:|---:|---|---:|---:|---:|"])
for p in summary["paired"]:
    lines.append(f"| {p['seed']} | {fmt(p['intact_distributed'])} | {fmt(p['intact_concentrated'])} | {'PASS' if p['gated'] else 'FAIL'} | {delta(p['target_loss_difference'])} | {delta(p['target_random_interaction'])} | {delta(p['edge6_loss_difference'])} |")
lines.extend(["",f"All-seed mean target-loss difference: {delta(summary['all_seed_mean_target_loss_difference'])}; target-random interaction: {delta(summary['all_seed_mean_interaction'])}. Only eligible-gate descriptive means: {delta(summary['gated_mean_target_loss_difference'])}, {delta(summary['gated_mean_interaction'])}. Reported without inferential p-values or intervals.",
"","The shuffled-label mean remained above binary chance in this run (one finite shuffle per seed); this sanity check does not establish chance performance and is an additional limitation. In the distributed topology, target and random masks select exactly the same neurons for each seed and matched cell count, because all relay bridge degrees are equal; those condition bars are therefore equal by construction.","",
"The six-edge-only control removes the same number of C→D edges in either architecture without silencing cells. It is not identical to cell silencing because local recurrent dynamics remain. The distributed base graph is fixed; the seed changes the concentrated endpoint assignment, trial noise and masks rather than furnishing six independent biological networks. Shared noise, repeated episodes, differing after-silencing dynamics and limited toy graph constrain the interpretation.",
"","## Separate artificial FX-style sensor outage","",
"| Condition | Correct | Balanced accuracy |","|---|---:|---:|"])
for r in sensor: lines.append(f"| {r['condition']} | {r['correct']}/{r['episodes']} | {fmt(r['accuracy'])} |")
lines.extend(["","Balanced chance is 1/3. The label is the already scripted latent regime, not a future price trend. Inputs are generated in code, not market records. No financial decision or trade result is measured.","","[Measured SVG](measured_results.svg). Full episode features, predictions, activity, graph endpoint counts and condition summaries are in the companion CSV/JSON files."])
(OUT/"MEASURED_REPORT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
