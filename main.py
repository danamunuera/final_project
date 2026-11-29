"""Run the 15-year Airbnb market simulation and generate Part 1 report graphs."""

from pathlib import Path
import random

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np
import pandas as pd

from final_project.city import City

# Simulation parameters from the project brief
CITY_SIZE = 10
N_STEPS = 180  # 15 years * 12 monthly steps
SEED = 42
AREA_RATES = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}
MAX_ASSETS_V1 = 2  # Proposed rule change: cap each host at 2 listings
# (A cap of 3 or more never binds: under the original rules no host ever owns more than 3-4 listings.)

# Colorblind-friendly palette for the four city quadrants
AREA_COLORS = {
    0: "#4E79A7",  # Bottom-left (100-200)
    1: "#F28E2B",  # Bottom-right (50-250)
    2: "#59A14F",  # Top-left (250-350)
    3: "#E15759",  # Top-right (150-450)
}
AREA_LABELS = {
    0: "Area 0: Bottom-Left ($100–$200)",
    1: "Area 1: Bottom-Right ($50–$250)",
    2: "Area 2: Top-Left ($250–$350)",
    3: "Area 3: Top-Right ($150–$450)",
}

REPORTS_DIR = Path(__file__).resolve().parent / "reports"


def set_seed(seed=SEED):
    """Set random seeds for both Python's random module and NumPy."""
    random.seed(seed)
    np.random.seed(seed)


def run_simulation(size=CITY_SIZE, area_rates=AREA_RATES, n_steps=N_STEPS, max_assets=None, seed=SEED):
    """Run the city simulation and record monthly market concentration metrics.

    Args:
        size (int): Grid side length (total listings = size ** 2).
        area_rates (dict[int, tuple[float, float]]): Nightly rate bounds per area.
        n_steps (int): Number of monthly iterations to simulate.
        max_assets (int | None): Optional listing cap per host (None = baseline rule).
        seed (int): Random seed for reproducibility.

    Returns:
        tuple[City, pd.DataFrame]: Final City state and monthly tracking history.
    """
    set_seed(seed)

    city = City(size=size, area_rates=area_rates, max_assets=max_assets)
    city.initialize()

    total_places = size * size
    total_hosts = len(city.hosts)
    history = []

    def snapshot(step_num, n_transactions):
        """Record concentration and displacement metrics at a given month."""
        asset_counts = sorted((len(h.assets) for h in city.hosts), reverse=True)
        top10_share = 100.0 * sum(asset_counts[:10]) / total_places
        displaced_pct = 100.0 * sum(1 for c in asset_counts if c == 0) / total_hosts
        max_owned = asset_counts[0]
        return {
            "step": step_num,
            "year": step_num / 12.0,
            "top10_share_pct": top10_share,
            "displaced_hosts_pct": displaced_pct,
            "max_listings_single_host": max_owned,
            "transactions": n_transactions,
        }

    # Record initial state at step 0 before monthly iterations begin
    history.append(snapshot(step_num=0, n_transactions=0))

    for _ in range(n_steps):
        transactions = city.iterate()
        history.append(snapshot(step_num=city.step, n_transactions=len(transactions)))

    return city, pd.DataFrame(history)


def compute_host_wealth(city):
    """Calculate each host's final wealth (current profits + latest value of owned places).

    Args:
        city (City): Completed City simulation instance.

    Returns:
        pd.DataFrame: DataFrame with host_id, area, profits, asset_value, and wealth,
            sorted in ascending order of total wealth.
    """
    rows = []
    for host in city.hosts:
        # Sum the most recent recorded sale price for every property the host owns
        asset_value = sum(
            city.places[pid].price[max(city.places[pid].price)]
            for pid in host.assets
        )
        rows.append(
            {
                "host_id": host.host_id,
                "area": host.area,
                "profits": host.profits,
                "asset_value": asset_value,
                "wealth": host.profits + asset_value,
                "n_assets": len(host.assets),
            }
        )

    return pd.DataFrame(rows).sort_values(by="wealth", ascending=True).reset_index(drop=True)


def plot_graph1_wealth(wealth_df, output_path):
    """Save vertical bar chart of host wealth sorted ascending and colored by origin area.

    Args:
        wealth_df (pd.DataFrame): Output from compute_host_wealth().
        output_path (Path): Destination file path (e.g., reports/graph1.png).
    """
    fig, ax = plt.subplots(figsize=(12, 6))

    bar_colors = [AREA_COLORS[area] for area in wealth_df["area"]]
    ax.bar(
        range(len(wealth_df)),
        wealth_df["wealth"] / 1_000_000,  # Scale to millions for cleaner y-axis labels
        color=bar_colors,
        width=0.85,
        edgecolor="none",
    )

    ax.set_title(
        "Final Host Wealth Distribution After 15 Years (180 Months)",
        fontsize=14,
        fontweight="bold",
        pad=14,
    )
    ax.set_xlabel("Hosts (sorted from lowest to highest final wealth)", fontsize=11)
    ax.set_ylabel("Total Wealth ($ Millions)", fontsize=11)

    ax.set_xlim(-1, len(wealth_df))
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    legend_handles = [
        Patch(facecolor=AREA_COLORS[a], label=AREA_LABELS[a])
        for a in sorted(AREA_COLORS)
    ]
    ax.legend(
        handles=legend_handles,
        title="Host Area of Origin",
        frameon=True,
        facecolor="white",
        edgecolor="#CCCCCC",
        loc="upper left",
    )

    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def plot_graph2_concentration(history_df, output_path, title_suffix):
    """Save time-series chart tracking market concentration and host displacement.

    Args:
        history_df (pd.DataFrame): Monthly tracking DataFrame from run_simulation().
        output_path (Path): Destination file path (graph2_v0.png or graph2_v1.png).
        title_suffix (str): Short label identifying baseline vs. modified rule.
    """
    fig, ax = plt.subplots(figsize=(10, 5.5))

    ax.plot(
        history_df["year"],
        history_df["top10_share_pct"],
        color="#1F4E79",
        linewidth=2.5,
        label="Top 10 Hosts' Share of Listings (%)",
    )
    ax.plot(
        history_df["year"],
        history_df["displaced_hosts_pct"],
        color="#E15759",
        linewidth=2.5,
        linestyle="--",
        label="Displaced Hosts Owning 0 Listings (%)",
    )

    # Annotate final Year 15 values directly on the chart for quick slide readability
    final_row = history_df.iloc[-1]
    ax.scatter(
        [final_row["year"], final_row["year"]],
        [final_row["top10_share_pct"], final_row["displaced_hosts_pct"]],
        color=["#1F4E79", "#E15759"],
        zorder=5,
    )
    ax.annotate(
        f"{final_row['top10_share_pct']:.0f}% (max {int(final_row['max_listings_single_host'])} listings/host)",
        xy=(final_row["year"], final_row["top10_share_pct"]),
        xytext=(-130, 8),
        textcoords="offset points",
        fontsize=9.5,
        fontweight="bold",
        color="#1F4E79",
    )
    ax.annotate(
        f"{final_row['displaced_hosts_pct']:.0f}% displaced",
        xy=(final_row["year"], final_row["displaced_hosts_pct"]),
        xytext=(-90, -16),
        textcoords="offset points",
        fontsize=9.5,
        fontweight="bold",
        color="#E15759",
    )

    ax.set_title(
        f"Market Concentration and Host Displacement Over 15 Years ({title_suffix})",
        fontsize=13,
        fontweight="bold",
        pad=14,
    )
    ax.set_xlabel("Simulation Time (Years)", fontsize=11)
    ax.set_ylabel("Percentage (%)", fontsize=11)
    ax.set_xlim(0, 15.3)
    ax.set_ylim(0, 100)
    ax.set_xticks(range(0, 16, 3))

    ax.grid(True, linestyle="--", alpha=0.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=True, facecolor="white", edgecolor="#CCCCCC", loc="upper left")

    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def main():
    """Run the 15-year simulation and export graph1.png, graph2_v0.png and graph2_v1.png."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    city, history = run_simulation(max_assets=None)
    wealth_df = compute_host_wealth(city)

    plot_graph1_wealth(wealth_df, REPORTS_DIR / "graph1.png")
    plot_graph2_concentration(
        history,
        REPORTS_DIR / "graph2_v0.png",
        title_suffix="Baseline Simulation",
    )

    # Modified rule (v1): same seed, so rates and demand match the baseline run
    _, history_v1 = run_simulation(max_assets=MAX_ASSETS_V1)
    plot_graph2_concentration(
        history_v1,
        REPORTS_DIR / "graph2_v1.png",
        title_suffix=f"Cap of {MAX_ASSETS_V1} Listings per Host",
    )

    print("Saved reports/graph1.png, graph2_v0.png and graph2_v1.png.")


if __name__ == "__main__":
    main()