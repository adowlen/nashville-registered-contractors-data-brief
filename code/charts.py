import json, os, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
s = json.load(open("stats.json"))
CHAR, AMBER, TEAL = "#23272e", "#e8a33d", "#2a9d8f"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": CHAR, "axes.edgecolor": "#999999",
                     "axes.labelcolor": CHAR, "xtick.color": CHAR, "ytick.color": CHAR})
def barh(items, title, xlabel, fname, color=TEAL):
    labels = ["\n".join(textwrap.wrap(i[0], 28)) for i in items][::-1]
    vals = [i[1] for i in items][::-1]
    fig, ax = plt.subplots(figsize=(9, 0.62*len(items)+1.8))
    ax.barh(labels, vals, color=color)
    for i, v in enumerate(vals):
        ax.text(v, i, f" {v:,}", va="center", fontsize=10)
    ax.set_xlim(0, max(vals)*1.18); ax.set_xlabel(xlabel); ax.set_title(title, loc="left", fontsize=13, weight="bold")
    ax.spines[["top", "right"]].set_visible(False); fig.tight_layout()
    fig.savefig(f"charts/{fname}", dpi=160); plt.close(fig); print(fname)
barh([(p["type"], p["rows"]) for p in s["top_professions"][:10]],
     "Registrations by profession type, top 10 of 111 types",
     "Registration rows (one row = one company x profession type), snapshot 2026-12-13",
     "chart_professions_top10.png")
barh([(c["city"].title(), c["rows"]) for c in s["geography"]["top_cities"][:10]],
     "Registrations by recorded city string, top 10",
     "Registration rows by City string as recorded, unmerged, snapshot 2026-12-13",
     "chart_cities_top10.png", color=AMBER)
# rows vs companies
fig, ax = plt.subplots(figsize=(8, 4.6))
vals = [s["rows"], s["companies"]]
ax.bar(["Registration rows\n(company x profession type)", "Distinct company\nname strings"], vals, color=[TEAL, AMBER])
for i, v in enumerate(vals):
    ax.text(i, v, f"{v:,}", ha="center", va="bottom", fontsize=13, weight="bold")
ax.set_ylim(0, max(vals)*1.15)
ax.set_title("The register counts registrations, not contractors", loc="left", fontsize=13, weight="bold")
ax.set_ylabel("Count, snapshot 2026-12-13")
ax.spines[["top", "right"]].set_visible(False); fig.tight_layout()
fig.savefig("charts/chart_rows_vs_companies.png", dpi=160); plt.close(fig); print("chart_rows_vs_companies.png")
