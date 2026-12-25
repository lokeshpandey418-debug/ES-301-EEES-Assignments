# Assignment 5: Rainwater Harvesting and Water Conservation Calculator

**Module 5 — Social Issues and the Environment** | **ES-301 / CSE-B / July–Dec 2026**  
**Student:** Lokesh Pandey (`0902CS251082`) | **Faculty:** Dr Namita Saxena | **Date:** 18.12.2026 | **Code:** [`rainwater_calc.py`](rainwater_calc.py)

## Objective
Estimate rooftop rainwater harvesting potential for a residential building using $V = \frac{A \times R \times C}{1000}$, compare it against annual water demand, and suggest practical conservation strategies.

## Algorithm
1. Start and read rooftop area `A` (m²), annual rainfall `R` (mm), collection efficiency `C` (`0.01–1.0`), occupants `N`, and per-person daily demand `D` (L/day).
2. Calculate `harvest_m3 = (A * R * C) / 1000` and `harvest_l = harvest_m3 * 1000`.
3. Calculate `annual_demand_l = N * D * 365` and `annual_demand_m3 = annual_demand_l / 1000`.
4. Compute demand coverage `% = (harvest_m3 / annual_demand_m3) * 100`, deficit/surplus, and equivalent days covered.
5. Display formatted summary, text budget comparison, and conservation recommendations.
6. Export `rainwater_budget_chart.png` if `matplotlib` is installed. Stop.

## Flowchart
```mermaid
flowchart TD
    S(["Start"]) --> M{"--sample flag?"}
    M -- Yes --> D["Load Apartment Complex case<br/>(A=850, R=1150, C=0.80, N=45, D=135)"]
    M -- No --> U["Input A, R, C, N & D"]
    D --> C["Compute V = A*R*C/1000,<br/>annual demand, % covered & balance"]
    U --> C
    C --> P["Print report, comparison bar & tips"]
    P --> G{"matplotlib available?"}
    G -- Yes --> E["Save rainwater_budget_chart.png"]
    G -- No --> I["Print install note"]
    E --> Z(["End"])
    I --> Z
```

## Graphical Representation
![Apartment Rainwater Harvesting Chart](rainwater_budget_chart.svg)

## Sample Input and Output
```bash
python rainwater_calc.py --sample
```
```text
==============================================================================
  RAINWATER HARVESTING & CONSERVATION REPORT  (Lokesh Pandey | 0902CS251082)
==============================================================================
  Rooftop Area (A)             : 850.00 m^2
  Annual Rainfall (R)          : 1,150.00 mm
  Collection Efficiency (C)    : 0.80
  Residents                    : 45 x 135.0 L/day
------------------------------------------------------------------------------
  Rainwater Harvested (V)      : 782.00 m^3/yr (782,000 L/yr)
  Annual Water Demand          : 2,217.38 m^3/yr (2,217,375 L/yr)
  Monthly Avg (Harvest/Demand) : 65.17 m^3 / 184.78 m^3
  Demand Fulfilled             : 35.27% (~128.7 days/year)
  Remaining Deficit            : 1,435.38 m^3/yr
```

## Conclusion
With an **850 m² rooftop**, **1,150 mm** annual rainfall, and **80% collection efficiency**, the apartment complex can harvest **782.00 m³ (782,000 litres)** of rainwater every year — covering **35.27%** of the **2,217.38 m³** annual demand (about **128.7 days** of water usage). Adding low-flow fixtures, greywater reuse, and groundwater recharge pits maximizes savings and lowers municipal water stress.
