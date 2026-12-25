# Assignment 2: Ecosystem Analysis — Food Chain and Energy Flow

**Module 2 — Ecosystems** | **ES-301 / CSE-B / July–Dec 2026**  
**Student:** Lokesh Pandey (`0902CS251082`) | **Faculty:** Dr Namita Saxena | **Date:** 18.12.2026 | **Code:** [`trophic_flow_sim.py`](trophic_flow_sim.py)

## Objective
Simulate energy flow across Producers (T1), Primary (T2), Secondary (T3), and Tertiary Consumers (T4) using the 10% energy transfer law and compare two distinct ecosystems.

## Algorithm
1. Start and set `LINDEMAN_RATIO = 0.10`.
2. Read names and initial producer energies (`> 0` kcal) for two ecosystems (`Pond Ecosystem` `32,000 kcal` and `Grassland Ecosystem` `6,400 kcal` in `--sample` mode).
3. For each ecosystem, iterate T1 → T4: transfer `10%` to the next level, mark `90%` as lost energy (except apex T4 where no higher consumer exists), and record `% of T1`.
4. Print individual energy distribution tables and total energy lost.
5. Print a side-by-side comparison table showing the exact ratio between both ecosystems and an ASCII energy pyramid.
6. Export linear & log10 grouped bar charts to `trophic_comparison_chart.png` when `matplotlib` is installed. Stop.

## Flowchart
```mermaid
flowchart TD
    S(["Start"]) --> R["Set LINDEMAN_RATIO = 0.10"]
    R --> M{"--sample flag?"}
    M -- Yes --> D["Load Pond (32,000) &<br/>Grassland (6,400 kcal)"]
    M -- No --> U["Input names & initial energies"]
    D --> C["Build trophic chains (T1 to T4)"]
    U --> C
    C --> P["Print tables, ratio comparison<br/>& text energy pyramid"]
    P --> G{"matplotlib available?"}
    G -- Yes --> E["Save trophic_comparison_chart.png"]
    G -- No --> N["Print install note"]
    E --> Z(["End"])
    N --> Z
```

## Graphical Representation
![Pond vs Grassland Trophic Energy Chart](trophic_comparison_chart.svg)

## Sample Input and Output
```bash
python trophic_flow_sim.py --sample
```
```text
[Pond Ecosystem] Initial Energy = 32,000.00 kcal
Trophic Level                    Available   Energy Lost   Transferred   % of T1
--------------------------------------------------------------------------------
Producers (T1)                   32,000.00     28,800.00      3,200.00   100.00%
Primary Consumers (T2)            3,200.00      2,880.00        320.00    10.00%
Secondary Consumers (T3)            320.00        288.00         32.00     1.00%
Tertiary Consumers (T4)              32.00          0.00          0.00     0.10%
--------------------------------------------------------------------------------
Total Loss (T1->T4): 31,968.00 kcal (99.90%)

[Grassland Ecosystem] Initial Energy = 6,400.00 kcal
Trophic Level                    Available   Energy Lost   Transferred   % of T1
--------------------------------------------------------------------------------
Producers (T1)                    6,400.00      5,760.00        640.00   100.00%
Primary Consumers (T2)              640.00        576.00         64.00    10.00%
Secondary Consumers (T3)             64.00         57.60          6.40     1.00%
Tertiary Consumers (T4)               6.40          0.00          0.00     0.10%
--------------------------------------------------------------------------------
Total Loss (T1->T4): 6,393.60 kcal (99.90%)

Ratio at every trophic level (Pond : Grassland) = 5.00:1
```

## Conclusion
At every step in both food chains, **90% of available energy is lost** and only **10%** transfers upward, leaving just **0.10%** at the tertiary level (**32 kcal** in the pond vs. **6.4 kcal** in the grassland). Because the pond starts with **5× higher producer energy**, it maintains five times more usable energy across all higher trophic levels.
