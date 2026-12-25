# Assignment 1: Renewable Energy Consumption and Efficiency Analysis

**Module 1 — Introduction to Energy Science** | **ES-301 / CSE-B / July–Dec 2026**  
**Student:** Lokesh Pandey (`0902CS251082`) | **Faculty:** Dr Namita Saxena | **Date:** 18.12.2026 | **Code:** [`energy_mix_analyzer.py`](energy_mix_analyzer.py)

## Objective
Analyse generation data from five energy sources (coal, petroleum, solar, wind, biomass), classify them into renewable and non-renewable groups, estimate conversion efficiencies, identify the largest contributor, and visualize shares.

## Algorithm
1. Start and initialize `EnergyMixAnalyzer` with five `EnergySource` records (`Coal`, `Petroleum`, `Solar`, `Wind`, `Biomass`) and typical efficiency ratings.
2. If `--sample` is supplied, load the Smart Township Grid dataset (`80,000 kWh` total); otherwise accept non-negative user inputs.
3. Sum total generation (`total`) and abort if `total <= 0`.
4. Separate generation into `ren_total` (`Solar`, `Wind`, `Biomass`) and `non_ren_total` (`Coal`, `Petroleum`).
5. Compute percentage share, estimated primary input (`output / efficiency`), weighted average efficiency, overall system output/input efficiency, and the peak energy source.
6. Print the formatted report table, classification totals, peak contributor, and ASCII bar chart.
7. If `matplotlib` is installed, export `energy_mix_chart.png` (bar graph + pie chart). Stop.

## Flowchart
```mermaid
flowchart TD
    S(["Start"]) --> I["Initialize EnergySource objects"]
    I --> M{"--sample flag?"}
    M -- Yes --> D["Load Smart Township dataset"]
    M -- No --> U["Prompt user for kWh values"]
    D --> C["Compute total, renewable split,<br/>efficiencies & peak source"]
    U --> C
    C --> P["Print table, summary & terminal bar chart"]
    P --> G{"matplotlib available?"}
    G -- Yes --> E["Save energy_mix_chart.png"]
    G -- No --> N["Print install note"]
    E --> Z(["End"])
    N --> Z
```

## Graphical Comparison
![Smart Township Energy Mix Chart](energy_mix_chart.svg)

## Sample Input and Output
```bash
python energy_mix_analyzer.py --sample
```
**Input (kWh):** Coal `22,400`, Petroleum `9,600`, Solar `26,400`, Wind `15,200`, Biomass `6,400`

```text
********************************************************************************
  ENERGY SOURCE MIX & EFFICIENCY SUMMARY  (Lokesh Pandey | 0902CS251082)
********************************************************************************
Source      Type              Output (kWh)     Share   Eff (%)    Input Est.
--------------------------------------------------------------------------------
Coal        Non-Renewable        22,400.00    28.00%     34.0%     65,882.35
Petroleum   Non-Renewable         9,600.00    12.00%     37.0%     25,945.95
Solar       Renewable            26,400.00    33.00%     21.0%    125,714.29
Wind        Renewable            15,200.00    19.00%     41.0%     37,073.17
Biomass     Renewable             6,400.00     8.00%     29.0%     22,068.97
--------------------------------------------------------------------------------
TOTAL                            80,000.00   100.00%

  Renewable Total      : 48,000.00 kWh (60.00%)
  Non-Renewable Total  : 32,000.00 kWh (40.00%)
  Top Contributor      : Solar (Renewable) - 26,400.00 kWh (33.00%)
  Weighted Efficiency  : 31.00% | System Output/Input: 28.91%
  Est. Primary Input   : 276,684.72 kWh

  CONTRIBUTION BAR CHART (Terminal View):
    Coal       : **************       28.00%
    Petroleum  : ******               12.00%
    Solar      : ****************     33.00%
    Wind       : **********           19.00%
    Biomass    : ****                  8.00%
```

## Conclusion
In this **80,000 kWh** township energy mix, **renewables provide 60.00% (48,000 kWh)** and **solar is the single largest source at 33.00% (26,400 kWh)**. Because solar PV has lower conversion efficiency (21%) than wind (41%), boosting wind and hybrid battery-backed storage alongside coal phase-down would further lift overall efficiency above **31.00%**.
