"""Render CSV/JSON results as a measured SVG and Markdown report, no packages."""
from collections import defaultdict
from pathlib import Path
from statistics import mean
import csv,json,sys
p=Path(sys.argv[1] if len(sys.argv)>1 else "results")
s=json.loads((p/"summary.json").read_text())
def read(name):
    with (p/name).open(encoding="utf-8") as f:return list(csv.DictReader(f))
rows=read("neuron_conditions.csv"); pilot=read("pilot_intact.csv")
by=defaultdict(list); lost=defaultdict(list)
for r in rows:
    by[r["topology"],r["condition"]].append(float(r["accuracy"]))
    lost[r["topology"],r["condition"]].append(int(r["lost_bridge_edges"]))
def pct(v):return f"{100*v:.1f}%" if v is not None else "n/a"
def pp(v):return f"{100*v:+.1f} pp" if v is not None else "n/a"
counts=s["selection"]["pilot_counts"]; width=s["selection"]["selected_width"]
conditions=("intact","target2","random2","target4","random4","edge6","no_relay")
lines=["# Secondary Relay Lattice feasibility — measured report","",
       f"Pilot selected width **{width}** recipient cells per nine-cell subgroup; pilot gate: **{'PASS' if s['selection']['pilot_gate_passed'] else 'FAIL'}**.",
       f"Held-out matched-intact cohort: **{s['gate_passed']}/8** (requires 6).",
       f"Status: **{'Feasibility gate met; report only descriptive synthetic effects.' if s['matched_cohort'] else 'Insufficient matched cohort; no resilience conclusion.'}**",
       "","## Intact-only calibration","","| Width | Pilot matched seeds |","|---:|---:|"]
for w,n in counts.items():lines.append(f"| {w} | {n}/4 |")
lines+=["","## All held-out conditions","", "| Condition | Distributed mean | Concentrated mean | Bridge links lost (distributed/concentrated mean) |","|---|---:|---:|---:|"]
for cond in conditions:lines.append(f"| {cond} | {pct(mean(by['distributed',cond]))} | {pct(mean(by['concentrated',cond]))} | {mean(lost['distributed',cond]):.1f} / {mean(lost['concentrated',cond]):.1f} |")
lines+=["","| Seed | Intact distributed | Intact concentrated | Gate | Target-2 loss contrast | Target/random interaction | Six-edge loss contrast |","|---|---:|---:|---|---:|---:|---:|"]
for x in s["pairs"]:lines.append(f"| {x['seed']} | {pct(x['distributed_accuracy'])} | {pct(x['concentrated_accuracy'])} | {'PASS' if x['gate'] else 'FAIL'} | {pp(x['target_loss_difference'])} | {pp(x['target_random_interaction'])} | {pp(x['edge6_loss_difference'])} |")
lines+=["",f"All-seed target-2 loss contrast: {pp(s['all_mean_target'])}; targeted-minus-random interaction: {pp(s['all_mean_interaction'])}. Matched-tier descriptive subset ({s['gate_passed']}/8): {pp(s['matched_mean_target'])} and {pp(s['matched_mean_interaction'])}. Positive values favor distributed for the loss contrast. No biological replicates, p-value, interval or real-world robustness claim.",
"", "**Mask audit:** For all eight held-out seeds, distributed target2 equals distributed random2 and distributed target4 equals distributed random4 in the recorded `silenced` cell IDs. The distributed graph has one bridge per relay endpoint, so its target ranking has a degree tie and the seeded tie order coincides with its random order. Concentrated masks differ in all eight seeds at both sizes. The interaction is consequently driven by differences between the two concentrated masks, and does not compare distinct targeted and random masks in both topologies. Target2 also loses 2 distributed versus 6 concentrated bridge edges; this bridge-count difference confounds an endpoint-concentration interpretation. The equal-six-edge control is informative but removes edges without silencing cells.",
"","## Label shuffle sanity (32 per seed per topology)","","| Topology | Number | Mean | Min–max | Above 50% |","|---|---:|---:|---:|---:|"]
for name,x in s["shuffle"].items():lines.append(f"| {name} | {x['n']} | {pct(x['mean'])} | {pct(x['minimum'])}–{pct(x['maximum'])} | {x['above_chance']} |")
lines+=["","Finite shuffled-label runs can be above chance and are correlated because they reuse balanced synthetic episodes. This control's complete spread is retained; high values do not imply an independent inferential effect.",
"","## Artificial FX-style sensor outage (unchanged reference example)","","| Condition | Accuracy | Correct / 96 |","|---|---:|---:|"]
for x in s["sensor"]:lines.append(f"| {x['condition']} | {pct(x['accuracy'])} | {x['correct']} / {x['episodes']} |")
lines+=["","This is current scripted regime classification on generated event summaries, not market data or prediction. The same sensor fixture as the reference is reproduced, not new financial evidence.",
"","[Actual measured chart](measured_results.svg). See all pilot rows, freeze record, paired test episodes, condition metrics, shuffle results and bridge endpoint counts in companion files."]
(p/"MEASURED_REPORT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1450" height="940" viewBox="0 0 1450 940" role="img" aria-labelledby="title desc">','<title id="title">Relay Lattice matched pilot measured results</title>','<desc id="desc">Pilot match counts by width, held-out accuracy grouped by topology, and the separate artificial sensor outage demonstration. Labels show actual gate results.</desc>','<rect width="1450" height="940" fill="#111827"/>']
def esc(x):return str(x).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def text(x,y,s,size=16,color="#d5e4ef",weight=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-family="system-ui,sans-serif" fill="{color}" font-weight="{weight}">{esc(s)}</text>')
def rect(x,y,w,h,c):svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}"/>')
text(52,58,"RELAY LATTICE / MATCHED RELAY PILOT",38,"#fbbf49",750)
text(52,94,"Measured secondary synthetic redesign • independent pilot and held-out seed banks",20)
rect(52,126,1346,56,"#25384d")
text(68,160,f"Selected width {width}  |  Pilot {'PASS' if s['selection']['pilot_gate_passed'] else 'FAIL'}  |  Held matched {s['gate_passed']}/8 (requires 6)  |  {'Feasibility met' if s['matched_cohort'] else 'No matched-cohort conclusion'}",20,"#fff1d6",700)
text(52,223,"A  /  Intact pilot match count (out of four seeds)",22,"#fff",700)
for i,(w,n) in enumerate(counts.items()):
    x=52+i*336
    rect(x,244,312,89,"#22334a")
    text(x+15,274,f"Width {w}",18)
    rect(x+15,291,210,12,"#3e4e63");rect(x+15,291,max(1,n*52.5),12,"#4ed7b7" if int(w)==width else "#89a7c7")
    text(x+235,304,f"{n}/4",20,"#fff",700)
text(52,379,"B  /  All eight held-out seeds — balanced accuracy",22,"#fff",700)
rect(940,363,15,15,"#4ed7b7");text(964,378,"Distributed",14)
rect(1080,363,15,15,"#fbbf49");text(1104,378,"Concentrated",14)
x0=225;wmax=1050;y0=403
for i,cond in enumerate(conditions):
    y=y0+i*41;text(52,y+21,cond,17)
    for k,t in enumerate(("distributed","concentrated")):
        value=mean(by[t,cond]);rect(x0,y+k*15,max(1,wmax*value),11,("#4ed7b7","#fbbf49")[k]);text(x0+wmax*value+8,y+11+k*15,pct(value),12)
svg.append(f'<line x1="{x0+wmax*.5}" y1="{y0-3}" x2="{x0+wmax*.5}" y2="{y0+281}" stroke="#9aadc0" stroke-dasharray="5 5"/>')
text(x0+wmax*.5+8,709,"50% chance",14)
text(52,751,"C  /  Separate artificial FX-style sensor outage",22,"#fff",700)
for i,r in enumerate(s["sensor"]):
    x=52+i*336;rect(x,774,312,104,"#22334a");text(x+14,804,r["condition"].replace("_"," "),16)
    rect(x+14,825,250,13,"#394b61");rect(x+14,825,max(1,250*r["accuracy"]),13,"#66b4f8");text(x+14,864,f"{r['correct']}/{r['episodes']} • {pct(r['accuracy'])}",19,"#fff",700)
text(52,916,"Scripted data only • No market prices or trade outcomes • Detailed label-shuffle and gate limitations in the report",15)
svg.append('</svg>');(p/"measured_results.svg").write_text("\n".join(svg)+"\n",encoding="utf-8")
