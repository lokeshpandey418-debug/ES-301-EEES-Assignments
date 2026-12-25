# ==============================================================================
# ES-301 (EEES) - Programming Assignment 4
# Title   : Environmental Pollution Monitoring and Analysis
# Student : Lokesh Pandey | Roll No: 0902CS251082 | Section: CSE-B | Sem: July-Dec 2026
# Faculty : Dr Namita Saxena | Date: 18.12.2026 | Deadline: 25.12.2026
# Run     : python pollution_analyzer.py [--sample]
# ==============================================================================

from pathlib import Path
from typing import Optional
import sys

LIMITS = {
    "aqi": 100.0,
    "ph_low": 6.5,
    "ph_high": 8.5,
    "turbidity": 5.0,
    "do_min": 5.0,
}

SAMPLE_READING = {
    "aqi": 235.0,
    "ph": 8.9,
    "turbidity": 6.2,
    "do": 5.4,
    "noise": 84.0,
    "noise_limit": 70.0,
}


def aqi_grade(value: float) -> str:
    bands = [
        (50, "Good"),
        (100, "Satisfactory"),
        (200, "Moderate"),
        (300, "Poor"),
        (400, "Very Poor"),
    ]
    for upper, name in bands:
        if value <= upper:
            return name
    return "Severe"


def ask_float(prompt: str, lo: float = 0.0, hi: Optional[float] = None) -> float:
    while True:
        try:
            v = float(input(prompt).strip())
            if v < lo or (hi is not None and v > hi):
                print(f"    Enter value between {lo} and {hi if hi is not None else 'inf'}.")
                continue
            return v
        except ValueError:
            print("    Invalid numeric entry.")


def read_inputs() -> dict:
    return {
        "aqi": ask_float("  AQI (0-500): ", 0, 500),
        "ph": ask_float("  Water pH (0-14): ", 0, 14),
        "turbidity": ask_float("  Turbidity (NTU): ", 0),
        "do": ask_float("  Dissolved Oxygen (mg/L): ", 0.1),
        "noise": ask_float("  Noise Level (dB): ", 0),
        "noise_limit": ask_float("  Permissible Noise Limit (dB): ", 1),
    }


def evaluate(data: dict):
    aqi_score = (data["aqi"] / LIMITS["aqi"]) * 100.0
    if data["ph"] < LIMITS["ph_low"]:
        ph_state, ph_dev = "Acidic (below 6.5)", LIMITS["ph_low"] - data["ph"]
    elif data["ph"] > LIMITS["ph_high"]:
        ph_state, ph_dev = "Alkaline (above 8.5)", data["ph"] - LIMITS["ph_high"]
    else:
        ph_state, ph_dev = "Normal (6.5-8.5)", 0.0
    ph_score = 100.0 + ph_dev * 50.0 if ph_dev > 0 else abs(data["ph"] - 7.5) * 100.0
    turb_score = (data["turbidity"] / LIMITS["turbidity"]) * 100.0
    do_score = (LIMITS["do_min"] / data["do"]) * 100.0
    noise_score = (data["noise"] / data["noise_limit"]) * 100.0

    rows = [
        ("Air Quality (AQI)", f"{data['aqi']:.1f}", "<= 100", aqi_score, data["aqi"] > LIMITS["aqi"]),
        ("Water pH", f"{data['ph']:.2f}", "6.5-8.5", ph_score, ph_dev > 0),
        ("Water Turbidity", f"{data['turbidity']:.1f} NTU", "<= 5.0 NTU", turb_score, data["turbidity"] > LIMITS["turbidity"]),
        ("Dissolved Oxygen", f"{data['do']:.1f} mg/L", ">= 5.0 mg/L", do_score, data["do"] < LIMITS["do_min"]),
        ("Noise Level", f"{data['noise']:.1f} dB", f"<= {data['noise_limit']:.1f} dB", noise_score, data["noise"] > data["noise_limit"]),
    ]
    worst = max(rows, key=lambda r: r[3])
    return rows, worst, ph_state


def print_report(data: dict):
    rows, worst, ph_state = evaluate(data)
    print("\n" + "=" * 82)
    print("  INDUSTRIAL BELT POLLUTION MONITORING REPORT  (Lokesh Pandey | 0902CS251082)")
    print("=" * 82)
    print(f"  AQI Classification : {data['aqi']:.1f} -> {aqi_grade(data['aqi'])}")
    print(f"  Water pH Check     : {data['ph']:.2f} -> {ph_state}")
    print(f"  Noise Comparison   : {data['noise']:.1f} dB vs {data['noise_limit']:.1f} dB limit (Diff: {data['noise'] - data['noise_limit']:+.1f} dB)")

    print(f"\n  {'Parameter':<20}{'Value':>14}{'Safe Limit':>16}{'Index':>11}{'Status':>12}")
    print("  " + "-" * 73)
    for name, val, lim, idx, bad in rows:
        print(f"  {name:<20}{val:>14}{lim:>16}{idx:>10.2f}%{'EXCEEDS' if bad else 'OK':>12}")

    print(f"\n  >> MOST POLLUTED PARAMETER: {worst[0]} (Normalized Index: {worst[3]:.2f}%)")

    print("\n  TERMINAL SEVERITY GRAPH (100% = Safe Limit):")
    for name, _, _, idx, _ in rows:
        print(f"    {name:<18} {'#' * int(round(idx / 8.0)):<32} {idx:6.2f}%")

    print("\n  RECOMMENDED CONTROL MEASURES:")
    if data["aqi"] > LIMITS["aqi"]:
        print("    - Air: Deploy particulate filters/scrubbers, tighten vehicle emission checks, and spray water at construction sites.")
    if ph_state != "Normal (6.5-8.5)":
        print("    - Water pH: Treat industrial effluents via neutralization tanks prior to discharge into drains/rivers.")
    if data["turbidity"] > LIMITS["turbidity"]:
        print("    - Turbidity: Add sedimentation basins and multi-media filtration before supply or discharge.")
    if data["do"] < LIMITS["do_min"]:
        print("    - Dissolved Oxygen: Control organic sewage inflow and install aerators.")
    if data["noise"] > data["noise_limit"]:
        print("    - Noise: Enforce acoustic enclosures, mufflers, green noise barriers, and daytime work schedules.")


def export_chart(data: dict, out_path: Path):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n[Note] Install matplotlib ('pip install matplotlib') for PNG chart export.")
        return

    rows, _, _ = evaluate(data)
    labels = [r[0] for r in rows]
    scores = [r[3] for r in rows]
    colors = ["#be123c" if r[4] else "#0f766e" for r in rows]

    fig, ax = plt.subplots(figsize=(10.5, 5))
    ax.bar(labels, scores, color=colors, edgecolor="#1e293b", linewidth=0.7)
    ax.axhline(100, color="#0f172a", linestyle="--", linewidth=1.4, label="Safe Limit (100%)")
    ax.set_ylabel("Severity Index (%)")
    ax.set_title("Normalized Pollution Levels vs. Safe Thresholds (Lokesh Pandey - 0902CS251082)", fontweight="bold")
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"\n[Saved] Chart exported to {out_path}")


def main():
    print("ES-301 Assignment 4 | Pollution Monitoring Analyzer | Lokesh Pandey (0902CS251082, CSE-B)")
    if "--sample" in sys.argv:
        data = dict(SAMPLE_READING)
    else:
        ans = input("Use sample dataset (Industrial Belt Station B)? [y/n]: ").strip().lower()
        data = dict(SAMPLE_READING) if ans == "y" else read_inputs()

    print_report(data)
    export_chart(data, Path(__file__).with_name("pollution_index_chart.png"))


if __name__ == "__main__":
    main()
