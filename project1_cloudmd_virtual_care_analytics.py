"""
CloudMD Project 1: Virtual Care Consultation Volume Analytics
XmR (monthly virtual consultation volume) + p-chart (same-day appointment rate)
Author: Nicholas Steven | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE   = "#1F4E79"
ORANGE = "#E36C09"
TEAL   = "#00B0A8"
RED    = "#C00000"
LGREY  = "#F2F2F2"

np.random.seed(80)

def consult_volume_xmr(n=24):
    base  = 28420.0
    noise = np.random.normal(0, 420, n)
    x = base + noise
    x[3]  = 44800.0   # COVID lockdown surge
    x[12] = 42200.0   # provincial virtual care fee code expansion
    x[20] = 19400.0   # post-lockdown normalization / in-person rebound
    mr     = np.abs(np.diff(x))
    mr_bar = mr.mean()
    x_bar  = x.mean()
    sigma  = mr_bar / 1.128
    ucl    = x_bar + 3 * sigma
    lcl    = max(0.0, x_bar - 3 * sigma)
    return x, x_bar, ucl, lcl

def sameday_pchart(n=24):
    p_bar = 0.842
    ni    = 2000
    ucl   = p_bar + 3 * np.sqrt(p_bar * (1 - p_bar) / ni)
    lcl   = max(0.0, p_bar - 3 * np.sqrt(p_bar * (1 - p_bar) / ni))
    base  = np.random.normal(p_bar, 0.002, n)
    p     = np.clip(base, p_bar - 0.008, p_bar + 0.008)
    p[4]  = 0.782   # COVID demand surge exceeded provider capacity
    p[13] = 0.904   # AI triage v2.0 priority queue deployment
    p[21] = 0.784   # provider contract renewal gap
    return p, p_bar, ucl, lcl

def plot_charts():
    months = [f"M{i+1}" for i in range(24)]
    x_vals, x_bar, ucl_x, lcl_x = consult_volume_xmr()
    p_vals, p_bar, ucl_p, lcl_p = sameday_pchart()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor("white")

    # Left: Consultation Volume XmR
    ax1.set_facecolor(LGREY)
    ax1.plot(range(24), x_vals / 1000, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax1.axhline(x_bar / 1000, color=TEAL, linestyle="--", linewidth=1.2, label=f"X-bar={x_bar/1000:.1f}K")
    ax1.axhline(ucl_x / 1000, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_x/1000:.1f}K")
    ax1.axhline(lcl_x / 1000, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_x/1000:.1f}K")

    ooc = [i for i in range(24) if x_vals[i] > ucl_x or x_vals[i] < lcl_x]
    for i in ooc:
        ax1.plot(i, x_vals[i] / 1000, "o", color=ORANGE, markersize=9, zorder=4)

    ann = {3: "COVID\nLockdown Surge", 12: "Fee Code\nExpansion", 20: "In-Person\nRebound"}
    for i, lbl in ann.items():
        offset = 10 if x_vals[i] > x_bar else -28
        ax1.annotate(lbl, (i, x_vals[i] / 1000), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    cats   = ["Primary Care\n42.4%", "Mental Health\n28.4%", "Specialist\n18.4%", "Chronic\n10.8%"]
    c_vals = [42.4, 28.4, 18.4, 10.8]
    c_col  = [BLUE, TEAL, ORANGE, RED]
    for j, (lbl, val, col) in enumerate(zip(cats, c_vals, c_col)):
        ax1.bar(14.8 + j * 2.1, val * 0.04, 1.6, bottom=lcl_x / 1000 + 0.3,
                color=col, alpha=0.82, zorder=3)
        ax1.text(14.8 + j * 2.1, lcl_x / 1000 + 0.3 + val * 0.04 + 0.1, lbl.split("\n")[1],
                 ha="center", fontsize=5.5, fontweight="bold")
        ax1.text(14.8 + j * 2.1, lcl_x / 1000 - 1.0, lbl.split("\n")[0], ha="center", fontsize=5.5, color=col)

    ax1.set_xticks(range(24))
    ax1.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax1.set_ylabel("Virtual Consultations Completed per Month (thousands)", fontsize=8)
    ax1.set_title("Virtual Consultation Volume XmR\n(X-bar=28.4K | COVID Lockdown +57.7% | Fee Code Expansion +48.5% | In-Person Rebound -31.7%)", fontsize=9, fontweight="bold", color=BLUE)
    ax1.legend(fontsize=7)
    ax1.grid(axis="y", alpha=0.4)
    ax1.tick_params(axis="y", labelsize=8)

    # Right: Same-Day Appointment p-chart
    ax2.set_facecolor(LGREY)
    ax2.plot(range(24), p_vals * 100, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax2.axhline(p_bar * 100, color=TEAL, linestyle="--", linewidth=1.2, label=f"p-bar={p_bar*100:.1f}%")
    ax2.axhline(ucl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_p*100:.1f}%")
    ax2.axhline(lcl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_p*100:.1f}%")

    ooc_p = [i for i in range(24) if p_vals[i] > ucl_p or p_vals[i] < lcl_p]
    for i in ooc_p:
        ax2.plot(i, p_vals[i] * 100, "o", color=ORANGE, markersize=9, zorder=4)

    ann_p = {4: "COVID Demand\nExceeds Capacity", 13: "AI Triage\nv2.0 Queue", 21: "Provider\nContract Gap"}
    for i, lbl in ann_p.items():
        offset = 12 if p_vals[i] > p_bar else -28
        ax2.annotate(lbl, (i, p_vals[i] * 100), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    ax2.set_xticks(range(24))
    ax2.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax2.set_ylabel("Appointment Requests Fulfilled Same Day (%)", fontsize=8)
    ax2.set_title("Same-Day Appointment Availability p-Chart\n(p-bar=84.2% | AI Triage +6.2pp | COVID Capacity -6.0pp | CPSO Virtual Care Standard)", fontsize=9, fontweight="bold", color=BLUE)
    ax2.legend(fontsize=7, loc="lower right")
    ax2.grid(axis="y", alpha=0.4)
    ax2.tick_params(axis="y", labelsize=8)

    fig.text(0.5, 0.01, "Nicholas Steven - github.com/nicholasstevenr",
             ha="center", fontsize=7, color="#888888", style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = "/sessions/focused-epic-turing/mnt/job application/Applications/CloudMD/chart_p1.png"
    plt.savefig(out, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Saved: {out}")

if __name__ == "__main__":
    plot_charts()
