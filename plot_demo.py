"""Plot the demo experiment loop from results.tsv -> docs/demo_progress.png"""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rows = list(csv.DictReader(open("results.tsv"), delimiter="\t"))
xs, ys, labels, status = [], [], [], []
for i, r in enumerate(rows):
    xs.append(i)
    ys.append(float(r["val_bpb"]))
    labels.append(r["description"])
    status.append(r["status"])

# best-so-far line (ignore crashes / worse)
best, best_so_far = float("inf"), []
for y, st in zip(ys, status):
    if st != "crash" and y < best:
        best = y
    best_so_far.append(best)

colors = {"keep": "#2ca02c", "discard": "#d62728", "crash": "#7f7f7f"}
fig, ax = plt.subplots(figsize=(11, 6))
ax.plot(xs, best_so_far, "--", color="#1f77b4", lw=2, label="best val_bpb so far", zorder=1)
for x, y, st in zip(xs, ys, status):
    yy = best_so_far[x] + 0.02 if st == "crash" else y  # park crashes near the line
    ax.scatter(x, yy, s=170, color=colors[st], edgecolor="black", zorder=3,
               marker="X" if st == "crash" else "o")
    tag = "CRASH" if st == "crash" else f"{y:.4f}"
    ax.annotate(tag, (x, yy), textcoords="offset points", xytext=(0, 12),
                ha="center", fontsize=8)

for x, lab in zip(xs, labels):
    ax.annotate(lab, (x, max(ys) + 0.015), rotation=30, ha="right",
                fontsize=8, color="#444")

from matplotlib.lines import Line2D
legend = [Line2D([0], [0], marker="o", color="w", markerfacecolor=c, markersize=11,
                 markeredgecolor="black", label=s) for s, c in colors.items()]
legend.append(Line2D([0], [0], ls="--", color="#1f77b4", label="best so far"))
ax.legend(handles=legend, loc="upper right")
ax.set_xlabel("experiment #")
ax.set_ylabel("val_bpb  (lower = better)")
ax.set_title("autoresearch demo: 6 autonomous experiments (Mac, 60s speed-mode budget)")
ax.set_xticks(xs)
ax.grid(alpha=0.25)
fig.tight_layout()
fig.savefig("docs/demo_progress.png", dpi=130)
print("saved docs/demo_progress.png")
print(f"baseline={ys[0]:.6f}  champion={min(b for b,s in zip(ys,status) if s!='crash'):.6f}")
