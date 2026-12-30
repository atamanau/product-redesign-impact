"""Render the figures from the same result sets as the tables."""

from matplotlib.figure import Figure
from matplotlib.ticker import PercentFormatter


INK, NORTH, SOUTH = "#162F49", "#006B68", "#8A457B"


def canvas(title, subtitle, left):
    fig = Figure(figsize=(10, 5.1), facecolor="white")
    fig.text(.045, .90, title, fontsize=16, weight="bold", color=INK)
    fig.text(.045, .83, subtitle, fontsize=11, color=INK)
    ax = fig.subplots()
    fig.subplots_adjust(left=left, right=.94, top=.70, bottom=.21)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, colors=INK, pad=8, labelsize=10)
    ax.set_axisbelow(True)
    return fig, ax


def render(tables, folder):
    folder.mkdir(parents=True, exist_ok=True)
    tasks = tables["task_changes"].pivot(index="task", columns="device", values="completions_per_1000")
    labels = {"policy_document": "Policy document", "payment_date": "Payment date",
              "annual_mileage": "Annual mileage", "claim_evidence": "Claim evidence"}
    fig, ax = canvas("How task completion changed by device",
                     "Change per 1,000 homepage visits in the North minus the change in the South.", .21)
    ax.set_yticks(range(len(labels)), labels.values())
    ax.invert_yaxis()
    for device, offset, colour in [("desktop", -.17, NORTH), ("mobile", .17, SOUTH)]:
        bars = ax.barh([n+offset for n in range(len(labels))], tasks.loc[list(labels), device],
                       height=.28, label=device.title(), color=colour)
        ax.bar_label(bars, fmt="%+.1f", padding=5, fontsize=10, color=colour, weight="bold")
    ax.axvline(0, color=INK, lw=1)
    ax.margins(x=.14)
    ax.grid(axis="x", color="#DDE6EB")
    ax.legend(frameon=False, loc="lower left", bbox_to_anchor=(0, 1), ncol=2)
    fig.text(.045, .055, "Each device uses its own visit total. Negative values mean a smaller gain or a larger drop in the North.",
             color=INK, fontsize=10)
    fig.savefig(folder / "tasks.png", dpi=150)

    weekly = tables["weekly"]
    fig, ax = canvas("Weekly task completion before and after the release",
                     "Share of homepage entries with a confirmed completion. Only the North received the new homepage.", .10)
    for region, colour, marker in [("North", NORTH, "o"), ("South", SOUTH, "s")]:
        for period, offset in [("Before", 0), ("After", 9)]:
            rates = weekly.loc[(weekly.region == region) & (weekly.period == period)].sort_values("week_start")
            ax.plot(range(offset, offset+len(rates)), rates.completion_pct, color=colour, marker=marker,
                    lw=2, label=region if not offset else None)
    ax.axvspan(7.5, 8.5, color="#E9EEF2")
    ax.set_xticks([0, 2, 4, 6, 8, 10, 12, 14, 16],
                  ["14 Jul", "28 Jul", "11 Aug", "25 Aug", "Release", "22 Sep", "6 Oct", "20 Oct", "3 Nov"])
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=1))
    ax.grid(axis="y", color="#DDE6EB")
    ax.legend(frameon=False, loc="lower left", bbox_to_anchor=(0, 1), ncol=2)
    fig.text(.045, .055, "Week starting Monday, 2025. The week of 8 September is excluded in both regions.",
             color=INK, fontsize=10)
    fig.savefig(folder / "weekly.png", dpi=150)

    gap = tables["weekly_gap"].sort_values("week_start")
    fig, ax = canvas("The gap between the regions, week by week",
                     "North minus South completion rate in percentage points. Lines show the average of each period.", .10)
    for period, offset in [("Before", 0), ("After", 9)]:
        weeks = gap.loc[gap.period == period]
        positions = range(offset, offset+len(weeks))
        ax.errorbar(positions, weeks.gap_pp, yerr=1.96*weeks.se_pp, fmt="o", color=NORTH, ecolor="#9DBFC0",
                    elinewidth=1.5, capsize=3)
        ax.hlines(weeks.gap_pp.mean(), offset-.3, offset+len(weeks)-.7, color=SOUTH, lw=2)
        ax.annotate(f"{weeks.gap_pp.mean():+.2f}".replace("-", "\u2212"),
                    (offset+len(weeks)-.6, weeks.gap_pp.mean()),
                    color=SOUTH, weight="bold", fontsize=10, va="center")
    ax.axhline(0, color=INK, lw=1)
    ax.axvspan(7.5, 8.5, color="#E9EEF2")
    ax.set_xticks([0, 2, 4, 6, 8, 10, 12, 14, 16],
                  ["14 Jul", "28 Jul", "11 Aug", "25 Aug", "Release", "22 Sep", "6 Oct", "20 Oct", "3 Nov"])
    ax.grid(axis="y", color="#DDE6EB")
    fig.text(.045, .055, "Bars span 1.96 standard errors either side: the weekly variation that sampling alone would produce.",
             color=INK, fontsize=10)
    fig.savefig(folder / "gap.png", dpi=150)
