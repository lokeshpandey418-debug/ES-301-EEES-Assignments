# Assignment 3: Biodiversity Assessment and Conservation Analysis

**Module 3 — Biodiversity and Its Conservation** | **ES-301 / CSE-B / July–Dec 2026**  
**Student:** Lokesh Pandey (`0902CS251082`) | **Faculty:** Dr Namita Saxena | **Date:** 18.12.2026 | **Code:** [`biodiversity_tracker.py`](biodiversity_tracker.py)

## Objective
Record plant (flora) and animal (fauna) species populations, classify species into common, endangered, and endemic categories, compute diversity metrics, and output a conservation action plan.

## Algorithm
1. Start and load the Valley Reserve dataset (`12` species: `6` flora, `6` fauna).
2. In interactive mode, allow optional additions with input validation.
3. Calculate `total_species`, `total_population`, lowest/highest population species, and category splits (`Common`, `Endangered`, `Endemic`).
4. Calculate the Shannon-Wiener Diversity Index `H' = -Σ(p_i * ln(p_i))`.
5. Print the species table, population summary, category distribution, and tailored conservation recommendations.
6. Export `valley_biodiversity_chart.png` if `matplotlib` is installed. Stop.

## Flowchart
```mermaid
flowchart TD
    S(["Start"]) --> L["Load 12 Valley Reserve species"]
    L --> M{"Interactive add?"}
    M -- Yes --> A["Validate & append SpeciesRecord"]
    A --> M
    M -- No --> C["Compute totals, min/max species,<br/>category % & Shannon H'"]
    C --> P["Display database & conservation plan"]
    P --> G{"matplotlib available?"}
    G -- Yes --> E["Save valley_biodiversity_chart.png"]
    G -- No --> N["Print install note"]
    E --> Z(["End"])
    N --> Z
```

## Graphical Representation
![Valley Reserve Biodiversity Chart](valley_biodiversity_chart.svg)

## Sample Input and Output
```bash
python biodiversity_tracker.py --sample
```
```text
============================================================================================
  VALLEY RESERVE BIODIVERSITY MONITORING REPORT  (Lokesh Pandey | 0902CS251082)
============================================================================================
Common Name             Scientific Name           Group   Status         Count     Share
--------------------------------------------------------------------------------------------
Banyan Tree             Ficus benghalensis        Flora   Common           210    18.77%
Bamboo                  Bambusa vulgaris          Flora   Common           380    33.96%
Mango Tree              Mangifera indica          Flora   Common           165    14.75%
Sandalwood Tree         Santalum album            Flora   Endangered        18     1.61%
Nilgiri Kurinji         Strobilanthes kunthiana   Flora   Endemic           45     4.02%
Red Sanders             Pterocarpus santalinus    Flora   Endangered        11     0.98%
Asian Elephant          Elephas maximus           Fauna   Endangered        15     1.34%
Nilgiri Tahr            Nilgiritragus hylocrius   Fauna   Endemic           24     2.14%
Malabar Pied Hornbill   Anthracoceros coronatus   Fauna   Endemic           31     2.77%
Wild Boar               Sus scrofa                Fauna   Common           120    10.72%
Common Langur           Semnopithecus entellus    Fauna   Common            96     8.58%
Great Indian Bustard    Ardeotis nigriceps        Fauna   Endangered         4     0.36%
--------------------------------------------------------------------------------------------

  Total Species        : 12 (Flora: 6, Fauna: 6)
  Total Population     : 1,119 individuals
  Lowest Population    : Great Indian Bustard (Endangered, 4 individuals)
  Highest Population   : Bamboo (Common, 380 individuals)
  Shannon Index (H')   : 1.9139

  CATEGORY DISTRIBUTION:
    Common     : 5 species (41.67%) |  971 individuals (86.77%)
    Endangered : 4 species (33.33%) |   48 individuals ( 4.29%)
    Endemic    : 3 species (25.00%) |  100 individuals ( 8.94%)
```

## Conclusion
Across **12 monitored species (1,119 individuals)**, **one-third (33.33%, 4 species)** are **endangered** yet account for only **4.29% (48 individuals)** of the total population, with the **Great Indian Bustard (4 individuals)** at highest risk. Dedicated anti-poaching enforcement, grassland habitat restoration, and protection of the **3 endemic species (25.00%)** are vital to maintain the reserve's healthy Shannon diversity (`H' = 1.9139`).
