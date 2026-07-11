import warnings
import logging
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import rcParams
from scipy.stats import poisson

# ── Suppress font warnings ───────────────────────────────────────────────────
logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
warnings.filterwarnings('ignore')

# ── Style ────────────────────────────────────────────────────────────────────
rcParams['axes.spines.top']   = False
rcParams['axes.spines.right'] = False

# ── Palette ──────────────────────────────────────────────────────────────────
RED   = "#e63946"
BLUE  = "#457b9d"
NAVY  = "#1d3557"
MUTED = "#6b7f8a"
LILAC = "#cdb4db"
SKY   = "#a2d2ff"
BG    = "#ffffff"

# ── Shared config ─────────────────────────────────────────────────────────────
W, H   = 10, 7
DPI    = 180
LAMBDA = 3
K_MAX  = 16

k_vals = np.arange(0, K_MAX + 1)
pmf    = poisson.pmf(k_vals, LAMBDA)

TAIL_THRESHOLD = 7


# ═════════════════════════════════════════════════════════════════════════════
# PANEL 1 — The Distribution
# ═════════════════════════════════════════════════════════════════════════════
fig1, ax = plt.subplots(figsize=(W, H), facecolor=BG)
ax.set_facecolor(BG)

colors = [RED if k >= TAIL_THRESHOLD else BLUE for k in k_vals]
ax.bar(k_vals, pmf, color=colors, width=0.65, zorder=3)

ax.axvline(LAMBDA, color=LILAC, linewidth=2, linestyle='--', zorder=4)
ax.text(LAMBDA + 0.2, max(pmf) * 0.97,
        f'λ = {LAMBDA}\navg: {LAMBDA} fraud/day',
        color=LILAC, fontsize=10, fontweight='bold', va='top')

tail_x = TAIL_THRESHOLD + (K_MAX - TAIL_THRESHOLD) / 2
tail_y = max(pmf[TAIL_THRESHOLD:]) + 0.012
ax.annotate('low prob,\nhigh impact',
            xy=(TAIL_THRESHOLD + 0.5, pmf[TAIL_THRESHOLD] + 0.003),
            xytext=(tail_x, tail_y + 0.025),
            color=RED, fontsize=9.5, fontweight='bold', ha='center',
            arrowprops=dict(arrowstyle='->', color=RED, lw=1.4))

peak_k = int(np.argmax(pmf))
ax.text(peak_k, pmf[peak_k] + 0.004,
        f'{pmf[peak_k]:.2f}',
        ha='center', va='bottom', fontsize=8.5, color=NAVY, fontweight='bold')

normal_patch = mpatches.Patch(color=BLUE, label='Expected range')
tail_patch   = mpatches.Patch(color=RED,  label='Tail  (k ≥ 7)')
ax.legend(handles=[normal_patch, tail_patch],
          loc='upper right', frameon=False,
          fontsize=10, labelcolor=NAVY)

ax.set_xlabel('Number of fraudulent transactions per day',
              fontsize=11, color=MUTED, labelpad=10)
ax.set_ylabel('Probability', fontsize=11, color=MUTED, labelpad=10)
ax.tick_params(colors=MUTED, labelsize=9)
ax.set_xlim(-0.8, K_MAX + 0.8)
ax.set_ylim(0, max(pmf) * 1.28)
ax.spines['left'].set_color('#dddddd')
ax.spines['bottom'].set_color('#dddddd')
for spine in ax.spines.values():
    spine.set_linewidth(0.8)

fig1.text(0.5, 0.97,
          'Poisson Distribution  ·  λ = 3',
          ha='center', va='top',
          fontsize=16, fontweight='bold', color=NAVY)
fig1.text(0.5, 0.91,
          'Average 3 fraud cases/day — but the tail tells a different story',
          ha='center', va='top',
          fontsize=11, color=MUTED, style='italic')

plt.tight_layout(rect=[0, 0, 1, 0.89])
fig1.savefig('post4_panel1.png', dpi=DPI, bbox_inches='tight', facecolor=BG)
plt.close()
print("Panel 1 saved.")


# ═════════════════════════════════════════════════════════════════════════════
# PANEL 2 — What happens when λ grows
# ═════════════════════════════════════════════════════════════════════════════
fig2, ax = plt.subplots(figsize=(W, H), facecolor=BG)
ax.set_facecolor(BG)

lambdas = [
    (3,  BLUE, 'λ = 3  (baseline)'),
    (6,  SKY,  'λ = 6  (fraud spike)'),
    (10, RED,  'λ = 10  (crisis)'),
]

bar_width = 0.26
offsets   = [-bar_width, 0, bar_width]

for (lam, col, label), offset in zip(lambdas, offsets):
    pmf_i = poisson.pmf(k_vals, lam)
    ax.bar(k_vals + offset, pmf_i,
           width=bar_width, color=col, label=label,
           alpha=0.92, zorder=3)

ax.legend(frameon=False, fontsize=10, labelcolor=NAVY, loc='upper right')

ax.set_xlabel('Number of fraudulent transactions per day',
              fontsize=11, color=MUTED, labelpad=10)
ax.set_ylabel('Probability', fontsize=11, color=MUTED, labelpad=10)
ax.tick_params(colors=MUTED, labelsize=9)
ax.set_xlim(-1, K_MAX + 1)
ax.spines['left'].set_color('#dddddd')
ax.spines['bottom'].set_color('#dddddd')
for spine in ax.spines.values():
    spine.set_linewidth(0.8)

ax.annotate('as λ grows, the entire\ndistribution shifts right\nand the tail gets heavier',
            xy=(10, poisson.pmf(10, 10)),
            xytext=(12.5, poisson.pmf(10, 10) + 0.04),
            color=RED, fontsize=9, fontweight='bold',
            arrowprops=dict(arrowstyle='->', color=RED, lw=1.3))

fig2.text(0.5, 0.97,
          'What happens when the fraud rate grows?',
          ha='center', va='top',
          fontsize=16, fontweight='bold', color=NAVY)
fig2.text(0.5, 0.91,
          'Same distribution, higher λ — the risk profile changes dramatically',
          ha='center', va='top',
          fontsize=11, color=MUTED, style='italic')

plt.tight_layout(rect=[0, 0, 1, 0.89])
fig2.savefig('post4_panel2.png', dpi=DPI, bbox_inches='tight', facecolor=BG)
plt.close()
print("Panel 2 saved.")