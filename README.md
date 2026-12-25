# ES-301 (EEES) — Programming Assignments (Lokesh Pandey | 0902CS251082)

- **Student:** Lokesh Pandey
- **Roll Number:** `0902CS251082`
- **Course:** ES-301 — Energy & Environmental Engineering (EEES)
- **Section / Term:** CSE-B | July–Dec 2026
- **Date Issued:** 18.12.2026 | **Deadline:** 25th Dec 2026
- **Faculty:** Dr Namita Saxena
- **Tech Stack:** Python 3.8+ (`matplotlib` optional for `.png` chart export; embedded `.svg` charts and terminal bars work out of the box)

## Assignments Index

| # | Module | Program | Docs & Visual |
| :-: | :--- | :--- | :--- |
| 1 | Module 1 — Energy Science | [`A1_Energy_Analysis/energy_mix_analyzer.py`](A1_Energy_Analysis/energy_mix_analyzer.py) | [`README.md`](A1_Energy_Analysis/README.md) · [`SVG`](A1_Energy_Analysis/energy_mix_chart.svg) |
| 2 | Module 2 — Ecosystems | [`A2_Food_Chain_Energy/trophic_flow_sim.py`](A2_Food_Chain_Energy/trophic_flow_sim.py) | [`README.md`](A2_Food_Chain_Energy/README.md) · [`SVG`](A2_Food_Chain_Energy/trophic_comparison_chart.svg) |
| 3 | Module 3 — Biodiversity | [`A3_Biodiversity_Monitor/biodiversity_tracker.py`](A3_Biodiversity_Monitor/biodiversity_tracker.py) | [`README.md`](A3_Biodiversity_Monitor/README.md) · [`SVG`](A3_Biodiversity_Monitor/valley_biodiversity_chart.svg) |
| 4 | Module 4 — Pollution | [`A4_Pollution_Analyzer/pollution_analyzer.py`](A4_Pollution_Analyzer/pollution_analyzer.py) | [`README.md`](A4_Pollution_Analyzer/README.md) · [`SVG`](A4_Pollution_Analyzer/pollution_index_chart.svg) |
| 5 | Module 5 — Social Issues | [`A5_Rainwater_Calculator/rainwater_calc.py`](A5_Rainwater_Calculator/rainwater_calc.py) | [`README.md`](A5_Rainwater_Calculator/README.md) · [`SVG`](A5_Rainwater_Calculator/rainwater_budget_chart.svg) |

## Quick Run

```bash
# Optional: enable PNG chart generation
pip install -r requirements.txt

# Run any program with its built-in sample dataset (--sample) or interactively (omit --sample)
python A1_Energy_Analysis/energy_mix_analyzer.py --sample
python A2_Food_Chain_Energy/trophic_flow_sim.py --sample
python A3_Biodiversity_Monitor/biodiversity_tracker.py --sample
python A4_Pollution_Analyzer/pollution_analyzer.py --sample
python A5_Rainwater_Calculator/rainwater_calc.py --sample
```
