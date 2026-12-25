# Assignment 4: Environmental Pollution Monitoring and Analysis

**Module 4 — Environmental Pollution** | **ES-301 / CSE-B / July–Dec 2026**  
**Student:** Lokesh Pandey (`0902CS251082`) | **Faculty:** Dr Namita Saxena | **Date:** 18.12.2026 | **Code:** [`pollution_analyzer.py`](pollution_analyzer.py)

## Objective
Monitor air quality (AQI), water quality (pH, turbidity, dissolved oxygen), and noise levels (dB) against permissible limits, determine the most polluted parameter, visualize levels, and recommend control measures.

## Algorithm
1. Start and load reference thresholds (`AQI <= 100`, `pH 6.5–8.5`, `Turbidity <= 5.0 NTU`, `DO >= 5.0 mg/L`).
2. Read measurements and the user-defined permissible noise limit (or load Industrial Belt Station B with `--sample`).
3. Classify AQI under the CPCB scale (`Good`, `Satisfactory`, `Moderate`, `Poor`, `Very Poor`, `Severe`).
4. Check pH range (`Acidic`, `Normal`, `Alkaline`), turbidity, DO, and noise exceedance.
5. Normalize each reading into a percentage severity index (`100%` = safe threshold) and select the highest-scoring parameter as `worst`.
6. Display report, severity table, terminal graph, and tailored control measures.
7. Export `pollution_index_chart.png` if `matplotlib` is installed. Stop.

## Flowchart
```mermaid
flowchart TD
    S(["Start"]) --> L["Load CPCB/WHO/BIS thresholds"]
    L --> M{"--sample flag?"}
    M -- Yes --> D["Load Industrial Belt Station B"]
    M -- No --> U["Read AQI, pH, turbidity, DO,<br/>noise dB & noise limit"]
    D --> E["Classify AQI & check all limits"]
    U --> E
    E --> N["Compute normalized severity index<br/>and find worst parameter"]
    N --> P["Print report, bar graph & measures"]
    P --> G{"matplotlib available?"}
    G -- Yes --> C["Save pollution_index_chart.png"]
    G -- No --> I["Print install note"]
    C --> Z(["End"])
    I --> Z
```

## Graphical Representation
![Industrial Belt Station B Pollution Chart](pollution_index_chart.svg)

## Sample Input and Output
```bash
python pollution_analyzer.py --sample
```
**Input:** AQI `235`, pH `8.9`, Turbidity `6.2 NTU`, DO `5.4 mg/L`, Noise `84.0 dB` (Limit: `70.0 dB`)

```text
==================================================================================
  INDUSTRIAL BELT POLLUTION MONITORING REPORT  (Lokesh Pandey | 0902CS251082)
==================================================================================
  AQI Classification : 235.0 -> Poor
  Water pH Check     : 8.90 -> Alkaline (above 8.5)
  Noise Comparison   : 84.0 dB vs 70.0 dB limit (Diff: +14.0 dB)

  Parameter                    Value      Safe Limit      Index      Status
  -------------------------------------------------------------------------
  Air Quality (AQI)            235.0          <= 100    235.00%     EXCEEDS
  Water pH                      8.90         6.5-8.5    120.00%     EXCEEDS
  Water Turbidity            6.2 NTU      <= 5.0 NTU    124.00%     EXCEEDS
  Dissolved Oxygen          5.4 mg/L     >= 5.0 mg/L     92.59%          OK
  Noise Level                84.0 dB      <= 70.0 dB    120.00%     EXCEEDS

  >> MOST POLLUTED PARAMETER: Air Quality (AQI) (Normalized Index: 235.00%)
```

## Conclusion
At Industrial Belt Station B, **Dissolved Oxygen (5.4 mg/L)** remains healthy, while four parameters exceed safe limits. **Air Quality (AQI = 235, "Poor", Index = 235.00%)** is by far the **most polluted parameter**, followed by turbidity (124.00%), alkaline pH (120.00%), and noise (120.00%). Deploying stack scrubbers, effluent neutralization/filtration, and industrial acoustic enclosures is recommended immediately.
