# ==============================================================================
# ES-301 (EEES) - Programming Assignment 2
# Title   : Ecosystem Analysis - Food Chain and Energy Flow
# Student : Lokesh Pandey | Roll No: 0902CS251082 | Section: CSE-B | Sem: July-Dec 2026
# Faculty : Dr Namita Saxena | Date: 18.12.2026 | Deadline: 25.12.2026
# Run     : python trophic_flow_sim.py [--sample]
# ==============================================================================

from pathlib import Path
import sys

LINDEMAN_RATIO = 0.10
LEVEL_NAMES = [
    "Producers (T1)",
    "Primary Consumers (T2)",
    "Secondary Consumers (T3)",
    "Tertiary Consumers (T4)",
]


class EcosystemChain:
    def __init__(self, title: str, producer_energy: float):
        self.title = title
        self.producer_energy = producer_energy
        self.levels = self._build_chain()

    def _build_chain(self):
        chain = []
        current = self.producer_energy
        for idx, name in enumerate(LEVEL_NAMES):
            final_level = idx == len(LEVEL_NAMES) - 1
            next_energy = 0.0 if final_level else current * LINDEMAN_RATIO
            heat_loss = 0.0 if final_level else current - next_energy
            chain.append({
                "level": name,
                "available": current,
                "loss": heat_loss,
                "passed_on": next_energy,
                "percent": (current / self.producer_energy) * 100.0,
            })
            current = next_energy
        return chain

    @property
    def total_loss(self) -> float:
        return sum(row["loss"] for row in self.levels)


def read_positive(label: str) -> float:
    while True:
        try:
            num = float(input(label).strip())
            if num > 0:
                return num
            print("    Value must be strictly positive.")
        except ValueError:
            print("    Enter a valid number.")


def print_table(eco: EcosystemChain):
    print(f"\n[{eco.title}] Initial Energy = {eco.producer_energy:,.2f} kcal")
    print(f"{'Trophic Level':<28}{'Available':>14}{'Energy Lost':>14}{'Transferred':>14}{'% of T1':>10}")
    print("-" * 80)
    for row in eco.levels:
        print(
            f"{row['level']:<28}{row['available']:>14,.2f}"
            f"{row['loss']:>14,.2f}{row['passed_on']:>14,.2f}{row['percent']:>9.2f}%"
        )
    print("-" * 80)
    print(f"Total Loss (T1->T4): {eco.total_loss:,.2f} kcal ({eco.total_loss / eco.producer_energy * 100:.2f}%)")


def compare(eco_a: EcosystemChain, eco_b: EcosystemChain):
    print("\n" + "=" * 80)
    print(f"COMPARISON: {eco_a.title} vs. {eco_b.title}")
    print("=" * 80)
    print(f"{'Trophic Level':<28}{eco_a.title:>18}{eco_b.title:>18}{'Ratio':>14}")
    print("-" * 80)
    for ra, rb in zip(eco_a.levels, eco_b.levels):
        ratio = ra["available"] / rb["available"] if rb["available"] else 0.0
        print(f"{ra['level']:<28}{ra['available']:>18,.2f}{rb['available']:>18,.2f}{ratio:>12.2f}:1")

    top_max = max(eco_a.producer_energy, eco_b.producer_energy)
    print("\nTEXT ENERGY PYRAMID:")
    for ra, rb in zip(eco_a.levels, eco_b.levels):
        bar_a = "=" * max(1, int(round((ra["available"] / top_max) * 28)))
        bar_b = "-" * max(1, int(round((rb["available"] / top_max) * 28)))
        print(f"  {ra['level']:<26} | A: {bar_a:<28} {ra['available']:>9,.1f} kcal")
        print(f"  {'':<26} | B: {bar_b:<28} {rb['available']:>9,.1f} kcal")


def export_chart(eco_a: EcosystemChain, eco_b: EcosystemChain, target: Path):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n[Note] Install matplotlib ('pip install matplotlib') for PNG chart export.")
        return

    vals_a = [r["available"] for r in eco_a.levels]
    vals_b = [r["available"] for r in eco_b.levels]
    short_labels = ["Producers", "Primary", "Secondary", "Tertiary"]
    xs = list(range(len(short_labels)))
    w = 0.35

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle(f"Energy Flow (10% Rule): {eco_a.title} vs. {eco_b.title} (Lokesh Pandey - 0902CS251082)", fontweight="bold")

    for ax, log_mode, subtitle in [(ax1, False, "Linear Scale"), (ax2, True, "Log10 Scale")]:
        ax.bar([i - w / 2 for i in xs], vals_a, w, label=eco_a.title, color="#4338ca")
        ax.bar([i + w / 2 for i in xs], vals_b, w, label=eco_b.title, color="#0d9488")
        ax.set_xticks(xs)
        ax.set_xticklabels(short_labels)
        ax.set_ylabel("Energy (kcal)")
        ax.set_title(subtitle)
        if log_mode:
            ax.set_yscale("log")
        ax.grid(axis="y", linestyle=":", alpha=0.5)
        ax.legend()

    plt.tight_layout(rect=[0, 0.02, 1, 0.93])
    plt.savefig(target, dpi=150)
    plt.close(fig)
    print(f"\n[Saved] Chart exported to {target}")


def main():
    print("ES-301 Assignment 2 | Ecosystem Energy Flow | Lokesh Pandey (0902CS251082, CSE-B)")
    if "--sample" in sys.argv:
        a = EcosystemChain("Pond Ecosystem", 32000.0)
        b = EcosystemChain("Grassland Ecosystem", 6400.0)
    else:
        ans = input("Use sample ecosystems (Pond vs. Grassland)? [y/n]: ").strip().lower()
        if ans == "y":
            a = EcosystemChain("Pond Ecosystem", 32000.0)
            b = EcosystemChain("Grassland Ecosystem", 6400.0)
        else:
            n1 = input("First ecosystem name: ").strip() or "Ecosystem A"
            e1 = read_positive(f"  Producer energy for {n1} (kcal): ")
            n2 = input("Second ecosystem name: ").strip() or "Ecosystem B"
            e2 = read_positive(f"  Producer energy for {n2} (kcal): ")
            a, b = EcosystemChain(n1, e1), EcosystemChain(n2, e2)

    print_table(a)
    print_table(b)
    compare(a, b)
    export_chart(a, b, Path(__file__).with_name("trophic_comparison_chart.png"))


if __name__ == "__main__":
    main()
