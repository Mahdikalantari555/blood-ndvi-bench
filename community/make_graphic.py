#!/usr/bin/env python3
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Blood red/black style
BG = "#0a0a0a"
RED = "#e01e26"
RED_DARK = "#7a0d12"
GREY = "#3a3a3a"
GREY_L = "#8a8a8a"
WHITE = "#f5f5f5"

labels = ["Blood 0.0.23", "C -O3", "Rust -O", "Python/NumPy"]
repeat20 = [185.0, 197.8, 241.0, 1511.0]
one_pass = [21.8, 21.5, 24.3, 470.4]
binary = ["181 KB", "17 KB", "365 KB", "—"]
colors = [RED, GREY_L, "#5a5a5a", GREY]

plt.rcParams["font.family"] = "DejaVu Sans"
fig, ax = plt.subplots(figsize=(16, 9), dpi=100)
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)

y = range(len(labels))[::-1]
bars = ax.barh(list(y), repeat20, height=0.58, color=colors, edgecolor="none")
# red glow edge on Blood bar
bars[0].set_edgecolor(RED)
bars[0].set_linewidth(2)

ax.set_yticks(list(y))
ax.set_yticklabels(labels, color=WHITE, fontsize=21, fontweight="bold")
ax.set_xlabel("median time, 20 NDVI passes in-process (ms) — lower is better",
              color=GREY_L, fontsize=16)
ax.set_xlim(0, 1750)
ax.tick_params(axis="x", colors=GREY_L, labelsize=14)
ax.tick_params(axis="y", length=0)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.xaxis.grid(True, color="#222222", linewidth=1)
ax.set_axisbelow(True)

for yi, v, b in zip(y, repeat20, binary):
    ax.text(v + 28, yi, f"{v:.0f} ms", va="center", color=WHITE,
            fontsize=22, fontweight="bold")
    ax.text(18, yi, f"binary {b}", va="center", color=WHITE, fontsize=12, alpha=0.85)

ax.set_title("NDVI on a real Sentinel-2 scene",
             color=WHITE, fontsize=38, fontweight="bold", loc="left", pad=46)
fig.text(0.07, 0.925, "2,156,486 pixels  ·  red + NIR  ·  mean NDVI 0.44976  ·  all four agree",
         color=RED, fontsize=19, fontweight="bold")
fig.text(0.07, 0.035,
         "One end-to-end CLI pass: Blood 21.8 ms · C 21.5 ms · Rust 24.3 ms · Python 470 ms\n"
         "Raw band input, single-threaded scalar loops vs vectorized NumPy, one machine. Median of 15 runs.",
         color=GREY_L, fontsize=14, linespacing=1.5)

plt.tight_layout(rect=[0.03, 0.09, 0.97, 0.88])
plt.savefig("community/ndvi-benchmark.png", facecolor=BG)
print("saved community/ndvi-benchmark.png")
