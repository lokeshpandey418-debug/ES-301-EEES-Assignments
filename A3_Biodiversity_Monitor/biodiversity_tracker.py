# ==============================================================================
# ES-301 (EEES) - Programming Assignment 3
# Title   : Biodiversity Assessment and Conservation Analysis
# Student : Lokesh Pandey | Roll No: 0902CS251082 | Section: CSE-B | Sem: July-Dec 2026
# Faculty : Dr Namita Saxena | Date: 18.12.2026 | Deadline: 25.12.2026
# Run     : python biodiversity_tracker.py [--sample]
# ==============================================================================

from dataclasses import dataclass
import math
from pathlib import Path
import sys


@dataclass
class SpeciesRecord:
    common_name: str
    scientific_name: str
    group: str      # Flora / Fauna
    status: str     # Common / Endangered / Endemic
    population: int


DEFAULT_RECORDS = [
    SpeciesRecord("Banyan Tree", "Ficus benghalensis", "Flora", "Common", 210),
    SpeciesRecord("Bamboo", "Bambusa vulgaris", "Flora", "Common", 380),
    SpeciesRecord("Mango Tree", "Mangifera indica", "Flora", "Common", 165),
    SpeciesRecord("Sandalwood Tree", "Santalum album", "Flora", "Endangered", 18),
    SpeciesRecord("Nilgiri Kurinji", "Strobilanthes kunthiana", "Flora", "Endemic", 45),
    SpeciesRecord("Red Sanders", "Pterocarpus santalinus", "Flora", "Endangered", 11),
    SpeciesRecord("Asian Elephant", "Elephas maximus", "Fauna", "Endangered", 15),
    SpeciesRecord("Nilgiri Tahr", "Nilgiritragus hylocrius", "Fauna", "Endemic", 24),
    SpeciesRecord("Malabar Pied Hornbill", "Anthracoceros coronatus", "Fauna", "Endemic", 31),
    SpeciesRecord("Wild Boar", "Sus scrofa", "Fauna", "Common", 120),
    SpeciesRecord("Common Langur", "Semnopithecus entellus", "Fauna", "Common", 96),
    SpeciesRecord("Great Indian Bustard", "Ardeotis nigriceps", "Fauna", "Endangered", 4),
]


def add_records(dataset):
    while True:
        choice = input("\nAdd a species record? [y/n]: ").strip().lower()
        if choice != "y":
            break
        name = input("  Common name: ").strip()
        if not name:
            print("    Name cannot be blank.")
            continue
        sci = input("  Scientific name: ").strip() or "N/A"
        group = input("  Group (Flora/Fauna): ").strip().title()
        if group not in ("Flora", "Fauna"):
            print("    Invalid group; use Flora or Fauna.")
            continue
        status = input("  Category (Common/Endangered/Endemic): ").strip().title()
        if status not in ("Common", "Endangered", "Endemic"):
            print("    Invalid category; use Common, Endangered, or Endemic.")
            continue
        try:
            pop = int(input("  Individual count: ").strip())
            if pop <= 0:
                raise ValueError
        except ValueError:
            print("    Enter a positive integer.")
            continue
        dataset.append(SpeciesRecord(name, sci, group, status, pop))
        print(f"    Added {name}.")


def analyze(dataset):
    total_species = len(dataset)
    total_pop = sum(r.population for r in dataset)
    lowest = min(dataset, key=lambda r: r.population)
    highest = max(dataset, key=lambda r: r.population)

    summary = {}
    for st in ("Common", "Endangered", "Endemic"):
        group = [r for r in dataset if r.status == st]
        pop_sum = sum(r.population for r in group)
        summary[st] = {
            "count": len(group),
            "species_pct": (len(group) / total_species) * 100.0,
            "pop": pop_sum,
            "pop_pct": (pop_sum / total_pop) * 100.0,
            "names": [r.common_name for r in group],
        }

    shannon = -sum((r.population / total_pop) * math.log(r.population / total_pop) for r in dataset)
    return total_species, total_pop, lowest, highest, summary, shannon


def print_report(dataset):
    total_sp, total_pop, low, high, summary, shannon = analyze(dataset)
    print("\n" + "=" * 92)
    print("  VALLEY RESERVE BIODIVERSITY MONITORING REPORT  (Lokesh Pandey | 0902CS251082)")
    print("=" * 92)
    print(f"{'Common Name':<24}{'Scientific Name':<26}{'Group':<8}{'Status':<12}{'Count':>8}{'Share':>10}")
    print("-" * 92)
    for r in dataset:
        pct = (r.population / total_pop) * 100.0
        print(f"{r.common_name:<24}{r.scientific_name:<26}{r.group:<8}{r.status:<12}{r.population:>8}{pct:>9.2f}%")
    print("-" * 92)

    flora = sum(1 for r in dataset if r.group == "Flora")
    fauna = total_sp - flora
    print(f"\n  Total Species        : {total_sp} (Flora: {flora}, Fauna: {fauna})")
    print(f"  Total Population     : {total_pop:,} individuals")
    print(f"  Lowest Population    : {low.common_name} ({low.status}, {low.population} individuals)")
    print(f"  Highest Population   : {high.common_name} ({high.status}, {high.population} individuals)")
    print(f"  Shannon Index (H')   : {shannon:.4f}")

    print("\n  CATEGORY DISTRIBUTION:")
    for st in ("Common", "Endangered", "Endemic"):
        s = summary[st]
        print(f"    {st:<11}: {s['count']} species ({s['species_pct']:5.2f}%) | {s['pop']:>4} individuals ({s['pop_pct']:5.2f}%)")

    print("\n  CONSERVATION ACTION PLAN:")
    endang = summary["Endangered"]
    endemic = summary["Endemic"]
    print(f"    1. Strict Protection ({', '.join(endang['names'])}): Anti-poaching enforcement, protected core zones, and ex-situ seed banks/breeding.")
    print(f"    2. High Endangered Share ({endang['species_pct']:.2f}%): Restrict deforestation, grazing, and infrastructure expansion inside reserve buffers.")
    print(f"    3. Endemic Habitat Care ({', '.join(endemic['names'])}): Conserve native microclimates and control invasive weeds.")
    print(f"    4. Emergency Recovery ({low.common_name} - only {low.population}): Continuous GPS/camera tracking and grassland restoration.")
    print("    5. Community Participation: Eco-tourism livelihood programs and school biodiversity awareness drives.")


def export_chart(dataset, out_path: Path):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n[Note] Install matplotlib ('pip install matplotlib') for PNG chart export.")
        return

    cmap = {"Common": "#0f766e", "Endangered": "#be123c", "Endemic": "#4338ca"}
    ordered = sorted(dataset, key=lambda r: r.population)
    names = [r.common_name for r in ordered]
    counts = [r.population for r in ordered]
    colors = [cmap[r.status] for r in ordered]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.8))
    fig.suptitle("Valley Reserve Biodiversity Assessment (Lokesh Pandey - 0902CS251082)", fontweight="bold")
    ax1.barh(names, counts, color=colors)
    ax1.set_xlabel("Individuals")
    ax1.set_title("Species Population Counts")
    ax1.grid(axis="x", linestyle=":", alpha=0.5)

    cats = ["Common", "Endangered", "Endemic"]
    cvals = [sum(1 for r in dataset if r.status == c) for c in cats]
    ax2.pie(cvals, labels=cats, colors=[cmap[c] for c in cats], autopct="%1.1f%%", startangle=90, wedgeprops={"edgecolor": "white"})
    ax2.set_title("Species Category Share")

    plt.tight_layout(rect=[0, 0.02, 1, 0.93])
    plt.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"\n[Saved] Chart exported to {out_path}")


def main():
    print("ES-301 Assignment 3 | Biodiversity Monitor | Lokesh Pandey (0902CS251082, CSE-B)")
    records = list(DEFAULT_RECORDS)
    if "--sample" not in sys.argv:
        add_records(records)
    print_report(records)
    export_chart(records, Path(__file__).with_name("valley_biodiversity_chart.png"))


if __name__ == "__main__":
    main()
