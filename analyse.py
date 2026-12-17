"""Reproduce the indexed footfall comparison published by City Hall."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
with (ROOT/"footfall.csv").open(newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))
assert len(rows)==3 and len({r["street"] for r in rows})==3
for row in rows:
    baseline=float(row["baseline_index"])
    current=float(row["reported_index"])
    assert baseline==100 and 0<=current
    row["change_pct"]=round((current-baseline)/baseline*100,1)
rows.sort(key=lambda r:r["change_pct"])
assert [r["change_pct"] for r in rows]==[-43,-17,-2]
with (ROOT/"results.csv").open("w",newline="",encoding="utf-8") as f:
    writer=csv.DictWriter(f,fieldnames=[*rows[0].keys()])
    writer.writeheader()
    writer.writerows(rows)

# The left edge of each bar is zero loss; length is the magnitude of decline.
# All values are observed published benchmark indices, not annual estimates.
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":15,"text.color":"#142b3b","axes.labelcolor":"#142b3b","xtick.color":"#506371"})
fig,ax=plt.subplots(figsize=(10,8),dpi=120,facecolor="#f6f5f0")
ax.set_facecolor("#f6f5f0")
fig.subplots_adjust(left=0.095,right=0.92,top=0.665,bottom=0.23)
fig.text(.095,.92,"LONDON  /  HIGH STREET DATA",fontsize=13,fontweight="bold",color="#506371")
fig.text(.095,.87,"What happened to\nOxford Street?",fontsize=30,fontweight="bold",va="top")
fig.text(.095,.715,"Footfall change from 2006 to the November 2024 benchmark",fontsize=14,color="#506371")
vals=[-r["change_pct"] for r in rows]
streets=[r["street"] for r in rows]
colors=["#b94331","#477687","#78959b"]
ys=list(range(3))
ax.barh(ys,vals,height=.36,color=colors,zorder=3)
for y,r,v,c in zip(ys,rows,vals,colors):
    ax.text(0,y-.32,r["street"],fontweight="bold",fontsize=17,ha="left",va="center")
    ax.text(v+.8,y,f'{r["change_pct"]:.0f}%',fontweight="bold",fontsize=20,color=c,ha="left",va="center")
ax.invert_yaxis()
ax.set_ylim(2.35,-.55)
ax.set_xlim(0,48)
ax.set_yticks([])
ax.set_xticks([0,10,20,30,40],labels=["0%","10%","20%","30%","40%"])
ax.grid(axis="x",color="#d9dfde",linewidth=.9,zorder=0)
for spine in ax.spines.values():spine.set_visible(False)
ax.tick_params(axis="x",length=0,pad=10)
ax.set_xlabel("Magnitude of footfall decline",labelpad=9,fontsize=12)
fig.text(.095,.125,"Each street is compared with its own 2006 baseline (index = 100).",fontsize=12,color="#506371")
fig.text(.095,.081,"Source: Greater London Authority, MD3394; NWEC footfall index,\nNovember 2024 benchmark. Not a continuous annual series.",fontsize=10.5,color="#506371",linespacing=1.4)
fig.savefig(ROOT/"footfall_comparison.png",dpi=160,facecolor=fig.get_facecolor())
fig.savefig(ROOT/"footfall_comparison.svg",facecolor=fig.get_facecolor())
print([(r["street"],r["change_pct"]) for r in rows])
