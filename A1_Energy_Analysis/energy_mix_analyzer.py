# ==============================================================================
# ES-301 (EEES) - Programming Assignment 1
# Title   : Renewable Energy Consumption and Efficiency Analysis
# Student : Lokesh Pandey | Roll No: 0902CS251082 | Section: CSE-B | Sem: July-Dec 2026
# Faculty : Dr Namita Saxena | Date: 18.12.2026 | Deadline: 25.12.2026
# Run     : python energy_mix_analyzer.py [--sample]
# ==============================================================================

from dataclasses import dataclass
from pathlib import Path
import sys


@dataclass
class EnergySource:
    name: str
    is_renewable: bool
    typical_efficiency: float
    generated_kwh: float = 0.0

    @property
    def label(self) -> str:
        return "Renewable" if self.is_renewable else "Non-Renewable"

    @property
    def estimated_input_kwh(self) -> float:
        return self.generated_kwh / (self.typical_efficiency / 100.0)


class EnergyMixAnalyzer:
    DEFAULT_SAMPLE = {
        "Coal": 22400.0,
        "Petroleum": 9600.0,
        "Solar": 26400.0,
        "Wind": 15200.0,
        "Biomass": 6400.0,
    }

    def __init__(self):
        self.sources = [
            EnergySource("Coal", False, 34.0),
            EnergySource("Petroleum", False, 37.0),
            EnergySource("Solar", True, 21.0),
            EnergySource("Wind", True, 41.0),
            EnergySource("Biomass", True, 29.0),
        ]

    def load_sample(self):
        for src in self.sources:
            src.generated_kwh = self.DEFAULT_SAMPLE[src.name]

    def prompt_values(self):
        print("\nEnter energy generated (kWh) for Bhopal/campus grid sources:")
        for src in self.sources:
            while True:
                try:
                    val = float(input(f"  {src.name} [{src.label}]: ").strip())
                    if val < 0:
                        print("    Error: energy cannot be negative.")
                        continue
                    src.generated_kwh = val
                    break
                except ValueError:
                    print("    Error: enter a valid number.")

    def compute_metrics(self):
        total = sum(s.generated_kwh for s in self.sources)
        if total <= 0:
            raise ValueError("Total energy generation must exceed 0 kWh.")

        ren_total = sum(s.generated_kwh for s in self.sources if s.is_renewable)
        non_ren_total = total - ren_total
        weighted_eff = sum(s.generated_kwh * s.typical_efficiency for s in self.sources) / total
        total_input = sum(s.estimated_input_kwh for s in self.sources)
        system_eff = (total / total_input) * 100.0
        peak = max(self.sources, key=lambda s: s.generated_kwh)

        return {
            "total": total,
            "ren_total": ren_total,
            "ren_pct": (ren_total / total) * 100.0,
            "non_ren_total": non_ren_total,
            "non_ren_pct": (non_ren_total / total) * 100.0,
            "weighted_eff": weighted_eff,
            "total_input": total_input,
            "system_eff": system_eff,
            "peak": peak,
        }

    def display_report(self, m):
        print("\n" + "*" * 80)
        print("  ENERGY SOURCE MIX & EFFICIENCY SUMMARY  (Lokesh Pandey | 0902CS251082)")
        print("*" * 80)
        print(f"{'Source':<12}{'Type':<16}{'Output (kWh)':>14}{'Share':>10}{'Eff (%)':>10}{'Input Est.':>14}")
        print("-" * 80)
        for s in self.sources:
            share = (s.generated_kwh / m["total"]) * 100.0
            print(
                f"{s.name:<12}{s.label:<16}{s.generated_kwh:>14,.2f}"
                f"{share:>9.2f}%{s.typical_efficiency:>9.1f}%{s.estimated_input_kwh:>14,.2f}"
            )
        print("-" * 80)
        print(f"{'TOTAL':<28}{m['total']:>14,.2f}{'100.00%':>10}")
        print(f"\n  Renewable Total      : {m['ren_total']:,.2f} kWh ({m['ren_pct']:.2f}%)")
        print(f"  Non-Renewable Total  : {m['non_ren_total']:,.2f} kWh ({m['non_ren_pct']:.2f}%)")
        peak_share = (m["peak"].generated_kwh / m["total"]) * 100.0
        print(f"  Top Contributor      : {m['peak'].name} ({m['peak'].label}) - {m['peak'].generated_kwh:,.2f} kWh ({peak_share:.2f}%)")
        print(f"  Weighted Efficiency  : {m['weighted_eff']:.2f}% | System Output/Input: {m['system_eff']:.2f}%")
        print(f"  Est. Primary Input   : {m['total_input']:,.2f} kWh")

        print("\n  CONTRIBUTION BAR CHART (Terminal View):")
        for s in self.sources:
            share = (s.generated_kwh / m["total"]) * 100.0
            print(f"    {s.name:<10} : {'*' * int(round(share / 2.0)):<20} {share:5.2f}%")

    def save_plot(self, out_path: Path):
        try:
            import matplotlib.pyplot as plt
        except ImportError:
            print("\n[Note] Install matplotlib ('pip install matplotlib') for PNG chart export.")
            return

        names = [s.name for s in self.sources]
        values = [s.generated_kwh for s in self.sources]
        palette = ["#0f766e" if s.is_renewable else "#b45309" for s in self.sources]

        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        fig.suptitle("Smart Township Energy Mix Comparison (Lokesh Pandey - 0902CS251082)", fontweight="bold")

        bars = axes[0].bar(names, values, color=palette, edgecolor="#1e293b", linewidth=0.7)
        axes[0].set_ylabel("Energy (kWh)")
        axes[0].set_title("Generation by Source")
        axes[0].grid(axis="y", linestyle=":", alpha=0.5)
        axes[0].set_ylim(0, max(values) * 1.2)
        for bar, val in zip(bars, values):
            axes[0].text(bar.get_x() + bar.get_width() / 2, val + max(values) * 0.02, f"{val:,.0f}", ha="center", fontsize=8.5)

        axes[1].pie(values, labels=names, colors=palette, autopct="%1.1f%%", startangle=90, wedgeprops={"edgecolor": "white"})
        axes[1].set_title("Share of Total Production")

        plt.tight_layout(rect=[0, 0.02, 1, 0.93])
        plt.savefig(out_path, dpi=150)
        plt.close(fig)
        print(f"\n[Saved] Chart exported to {out_path}")


def main():
    analyzer = EnergyMixAnalyzer()
    print("ES-301 Assignment 1 | Renewable Energy Analysis | Lokesh Pandey (0902CS251082, CSE-B)")
    if "--sample" in sys.argv:
        analyzer.load_sample()
    else:
        ans = input("Use sample dataset (Smart Township Grid)? [y/n]: ").strip().lower()
        analyzer.load_sample() if ans == "y" else analyzer.prompt_values()

    metrics = analyzer.compute_metrics()
    analyzer.display_report(metrics)
    analyzer.save_plot(Path(__file__).with_name("energy_mix_chart.png"))


if __name__ == "__main__":
    main()
