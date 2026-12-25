# ==============================================================================
# ES-301 (EEES) - Programming Assignment 5
# Title   : Rainwater Harvesting and Water Conservation Calculator
# Student : Lokesh Pandey | Roll No: 0902CS251082 | Section: CSE-B | Sem: July-Dec 2026
# Faculty : Dr Namita Saxena | Date: 18.12.2026 | Deadline: 25.12.2026
# Formula : V = (A * R * C) / 1000
# Run     : python rainwater_calc.py [--sample]
# ==============================================================================

from pathlib import Path
from typing import Optional
import sys

SAMPLE_CASE = {
    "area": 850.0,
    "rainfall": 1150.0,
    "efficiency": 0.80,
    "people": 45,
    "daily_l": 135.0,
}


def ask_number(prompt: str, min_val: float, max_val: Optional[float] = None, as_int: bool = False):
    while True:
        try:
            val = int(input(prompt).strip()) if as_int else float(input(prompt).strip())
            if val < min_val or (max_val is not None and val > max_val):
                print(f"    Enter a value >= {min_val}" + (f" and <= {max_val}." if max_val is not None else "."))
                continue
            return val
        except ValueError:
            print("    Invalid input; please re-enter.")


def compute(cfg: dict) -> dict:
    harvest_m3 = (cfg["area"] * cfg["rainfall"] * cfg["efficiency"]) / 1000.0
    harvest_l = harvest_m3 * 1000.0
    daily_demand_l = cfg["people"] * cfg["daily_l"]
    annual_demand_l = daily_demand_l * 365.0
    annual_demand_m3 = annual_demand_l / 1000.0
    pct_covered = (harvest_m3 / annual_demand_m3) * 100.0
    deficit_m3 = annual_demand_m3 - harvest_m3
    days_covered = harvest_l / daily_demand_l
    return {
        "harvest_m3": harvest_m3,
        "harvest_l": harvest_l,
        "annual_demand_l": annual_demand_l,
        "annual_demand_m3": annual_demand_m3,
        "pct_covered": pct_covered,
        "deficit_m3": deficit_m3,
        "days_covered": days_covered,
        "monthly_harvest": harvest_m3 / 12.0,
        "monthly_demand": annual_demand_m3 / 12.0,
    }


def show_report(cfg: dict, res: dict):
    print("\n" + "=" * 78)
    print("  RAINWATER HARVESTING & CONSERVATION REPORT  (Lokesh Pandey | 0902CS251082)")
    print("=" * 78)
    print(f"  Rooftop Area (A)             : {cfg['area']:,.2f} m^2")
    print(f"  Annual Rainfall (R)          : {cfg['rainfall']:,.2f} mm")
    print(f"  Collection Efficiency (C)    : {cfg['efficiency']:.2f}")
    print(f"  Residents                    : {cfg['people']} x {cfg['daily_l']:.1f} L/day")
    print("-" * 78)
    print(f"  Rainwater Harvested (V)      : {res['harvest_m3']:,.2f} m^3/yr ({res['harvest_l']:,.0f} L/yr)")
    print(f"  Annual Water Demand          : {res['annual_demand_m3']:,.2f} m^3/yr ({res['annual_demand_l']:,.0f} L/yr)")
    print(f"  Monthly Avg (Harvest/Demand) : {res['monthly_harvest']:,.2f} m^3 / {res['monthly_demand']:,.2f} m^3")
    print(f"  Demand Fulfilled             : {res['pct_covered']:.2f}% (~{res['days_covered']:.1f} days/year)")
    if res["deficit_m3"] > 0:
        print(f"  Remaining Deficit            : {res['deficit_m3']:,.2f} m^3/yr")
    else:
        print(f"  Annual Surplus               : {abs(res['deficit_m3']):,.2f} m^3/yr")

    scale = max(res["harvest_m3"], res["annual_demand_m3"])
    print("\n  ANNUAL WATER COMPARISON:")
    print(f"    Harvested | {'=' * max(1, int(round(res['harvest_m3'] / scale * 32))):<32} {res['harvest_m3']:,.2f} m^3")
    print(f"    Demand    | {'#' * max(1, int(round(res['annual_demand_m3'] / scale * 32))):<32} {res['annual_demand_m3']:,.2f} m^3")

    print("\n  WATER CONSERVATION SUGGESTIONS:")
    print("    1. Fit leaf screens and first-flush diverters before directing roof runoff to storage tanks.")
    print("    2. Use low-flow faucets, dual-flush toilets, and periodic leak checks to trim daily demand.")
    print("    3. Recycle greywater from washing/showers for landscaping and toilet flushing.")
    print("    4. Construct percolation/recharge pits for monsoon overflow to raise groundwater tables.")


def export_chart(res: dict, out_path: Path):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n[Note] Install matplotlib ('pip install matplotlib') for PNG chart export.")
        return

    deficit = max(0.0, res["deficit_m3"])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    fig.suptitle("Apartment Rainwater Harvesting Analysis (Lokesh Pandey - 0902CS251082)", fontweight="bold")

    ax1.bar(["Harvested", "Annual Demand", "Deficit"], [res["harvest_m3"], res["annual_demand_m3"], deficit], color=["#0284c7", "#334155", "#ea580c"])
    ax1.set_ylabel("Volume (m^3/year)")
    ax1.set_title("Water Budget")
    ax1.grid(axis="y", linestyle=":", alpha=0.5)

    covered = min(res["harvest_m3"], res["annual_demand_m3"])
    rem = max(0.0, res["annual_demand_m3"] - covered)
    ax2.pie([covered, rem] if rem > 0 else [1], labels=["Rainwater", "External Supply"] if rem > 0 else ["100% Fulfilled"], colors=["#0284c7", "#ea580c"] if rem > 0 else ["#0284c7"], autopct="%1.1f%%", startangle=90, wedgeprops={"edgecolor": "white"})
    ax2.set_title("Demand Coverage Share")

    plt.tight_layout(rect=[0, 0.02, 1, 0.93])
    plt.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"\n[Saved] Chart exported to {out_path}")


def main():
    print("ES-301 Assignment 5 | Rainwater Harvesting Calculator | Lokesh Pandey (0902CS251082, CSE-B)")
    if "--sample" in sys.argv:
        cfg = dict(SAMPLE_CASE)
    else:
        ans = input("Use sample dataset (Residential Apartment Complex)? [y/n]: ").strip().lower()
        if ans == "y":
            cfg = dict(SAMPLE_CASE)
        else:
            cfg = {
                "area": ask_number("  Rooftop area A (m^2): ", 0.1),
                "rainfall": ask_number("  Annual rainfall R (mm): ", 0.1),
                "efficiency": ask_number("  Collection efficiency C (0.01-1.0): ", 0.01, 1.0),
                "people": ask_number("  Number of people: ", 1, as_int=True),
                "daily_l": ask_number("  Daily water use per person (L/day): ", 0.1),
            }

    res = compute(cfg)
    show_report(cfg, res)
    export_chart(res, Path(__file__).with_name("rainwater_budget_chart.png"))


if __name__ == "__main__":
    main()
