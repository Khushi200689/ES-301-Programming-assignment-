# ES-301 Programming Assignments (1–5)

**Course:** ES-301  
**Semester:** July–December 2026  
**Faculty:** Dr. Namita Saxena  
**Submission deadline mentioned in assignment:** 25 December 2026

This repository contains Python solutions for all five assignments in the supplied ES-301 assignment sheet. Each program is executable and includes input validation, a report, and (where required) a graph.

## Requirements

- Python 3.8 or newer
- Matplotlib for graphs (optional for Assignments 1, 2 and 4)

Install the graph library:

```bash
python -m pip install -r requirements.txt
```

If Matplotlib is not installed, the relevant programs still run and display a message that the graph was skipped.

## Files

| File | Assignment |
|---|---|
| `assignment1_energy_analysis.py` | Renewable Energy Consumption and Efficiency Analysis |
| `assignment2_ecosystem_energy_flow.py` | Ecosystem Analysis – Food Chain and Energy Flow |
| `assignment3_biodiversity_assessment.py` | Biodiversity Assessment and Conservation Analysis |
| `assignment4_pollution_monitoring.py` | Environmental Pollution Monitoring and Analysis |
| `assignment5_rainwater_harvesting.py` | Rainwater Harvesting and Water Conservation Calculator |

## How to run

Open a terminal in this folder and run the required file:

```bash
python assignment1_energy_analysis.py
python assignment2_ecosystem_energy_flow.py
python assignment3_biodiversity_assessment.py
python assignment4_pollution_monitoring.py
python assignment5_rainwater_harvesting.py
```

Run one program at a time and enter the values requested on screen.

---

# Assignment 1: Renewable Energy Consumption and Efficiency Analysis

## Algorithm

1. Start.
2. Define the five energy sources: coal, petroleum, solar, wind and biomass.
3. Accept generated energy in kWh for each source.
4. Validate that every entered value is non-negative.
5. Calculate total energy generated.
6. Classify coal and petroleum as non-renewable; classify solar, wind and biomass as renewable.
7. Calculate renewable and non-renewable totals.
8. Calculate each source's percentage contribution to total energy.
9. Identify the source with maximum generation.
10. Display the summary and plot a bar graph.
11. Stop.

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Input energy for five sources]
    B --> C[Validate non-negative values]
    C --> D[Calculate total and renewable/non-renewable totals]
    D --> E[Calculate percentage contribution]
    E --> F[Find maximum energy source]
    F --> G[Display summary and bar graph]
    G --> H([Stop])
```

## Sample input

```text
Coal: 500
Petroleum: 300
Solar: 200
Wind: 150
Biomass: 50
```

## Sample output (key results)

```text
Total energy: 1200.00 kWh
Renewable energy: 400.00 kWh
Non-renewable energy: 800.00 kWh
Renewable share: 33.33%
Maximum contribution: Coal (500.00 kWh)
```

## Conclusion

The program compares energy generation from five sources, calculates their percentage contributions and separates renewable from non-renewable energy. The graph makes the contribution of each source easier to compare.

---

# Assignment 2: Ecosystem Analysis – Food Chain and Energy Flow

## Algorithm

1. Start.
2. Accept initial producer-level energy for forest and grassland ecosystems.
3. Validate both values as non-negative.
4. Apply the 10% energy transfer rule to calculate energy at primary, secondary and tertiary consumer levels.
5. Calculate energy lost between successive levels.
6. Display the energy available and energy lost at each level in tabular form.
7. Compare the two ecosystems.
8. Plot energy available at all trophic levels.
9. Stop.

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Input forest and grassland producer energy]
    B --> C[Validate input]
    C --> D[Transfer 10 percent to next trophic level]
    D --> E[Calculate energy lost at each level]
    E --> F[Display tables and compare ecosystems]
    F --> G[Plot energy flow graph]
    G --> H([Stop])
```

## Sample input

```text
Forest initial energy: 10000
Grassland initial energy: 8000
```

## Sample output (key results)

```text
FOREST ECOSYSTEM
Producers: 10000.00 kJ
Primary consumers: 1000.00 kJ
Secondary consumers: 100.00 kJ
Tertiary consumers: 10.00 kJ

GRASSLAND ECOSYSTEM
Producers: 8000.00 kJ
Primary consumers: 800.00 kJ
Secondary consumers: 80.00 kJ
Tertiary consumers: 8.00 kJ

Forest has greater initial producer energy.
```

## Conclusion

The program demonstrates the 10% energy transfer rule. It shows that only a small fraction of energy passes to the next trophic level and compares energy flow in forest and grassland ecosystems.

---

# Assignment 3: Biodiversity Assessment and Conservation Analysis

## Algorithm

1. Start.
2. Accept the number of species records.
3. For each species, input its name, population and category.
4. Validate the population and category.
5. Store the records.
6. Calculate the total number of species and total population.
7. Count endangered species and calculate their percentage among all recorded species.
8. Find the species having the lowest population.
9. Display the biodiversity database and conservation suggestions based on categories and population.
10. Stop.

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Input number of species]
    B --> C[Input name, population and category for each]
    C --> D[Validate and store records]
    D --> E[Calculate species count and total population]
    E --> F[Calculate endangered percentage]
    F --> G[Find lowest population species]
    G --> H[Display report and conservation measures]
    H --> I([Stop])
```

## Sample input

```text
Number of records: 3

Species: Tiger
Population: 20
Category: endangered

Species: Neem
Population: 100
Category: common

Species: Lion-tailed Macaque
Population: 15
Category: endemic
```

## Sample output (key results)

```text
Total species: 3
Total population: 135
Endangered species: 1 (33.33%)

Species with lowest population:
- Lion-tailed Macaque (15 individuals)
```

## Conclusion

The program stores and analyses species population data, identifies the species with the lowest population and calculates the percentage of endangered species. It also provides basic conservation suggestions based on the recorded categories.

---

# Assignment 4: Environmental Pollution Monitoring and Analysis

## Algorithm

1. Start.
2. Input AQI, water pH, turbidity, dissolved oxygen, recorded noise and user-defined permissible noise limit.
3. Classify AQI into the relevant category.
4. Check whether pH lies between 6.5 and 8.5.
5. Compare recorded noise with the entered permissible limit.
6. Calculate screening scores for the entered environmental parameters and identify the highest concern.
7. Display the pollution report and prevention measures.
8. Generate a comparison graph.
9. Stop.

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Input air, water and noise parameters]
    B --> C[Classify AQI]
    C --> D[Check pH and noise limit]
    D --> E[Calculate screening scores]
    E --> F[Identify highest concern]
    F --> G[Display report and control measures]
    G --> H[Generate graph]
    H --> I([Stop])
```

## Sample input

```text
AQI: 180
Water pH: 7.2
Turbidity: 8
Dissolved oxygen: 4
Noise level: 75
Permissible noise limit: 65
```

## Sample output (key results)

```text
AQI: 180.00 - Moderately polluted
Water pH: 7.20 - Within normal range (6.5-8.5)
Noise: 75.00 dB - Above user-defined limit (65.00 dB)

Highest concern by screening score: Air (AQI)
```

## Conclusion

The program evaluates air, water and noise observations, classifies AQI, checks the specified pH range and compares noise with a user-defined limit. It provides basic pollution-control suggestions and a graph for parameter comparison.

**Note:** The graph compares recorded or derived values with different units. It is a screening aid, not a scientifically standardized combined pollution index. Turbidity and dissolved-oxygen interpretation may require local standards and laboratory context.

---

# Assignment 5: Rainwater Harvesting and Water Conservation Calculator

## Algorithm

1. Start.
2. Input rooftop area, annual rainfall and collection efficiency.
3. Validate that area and rainfall are non-negative and efficiency is between 0 and 1.
4. Calculate harvested rainwater using `V = A × R × C / 1000`.
5. Input number of people and daily water consumption per person.
6. Calculate annual water demand in litres and convert it into cubic metres.
7. Calculate the percentage of annual demand that can be met by harvested rainwater.
8. Display the results and water-conservation measures.
9. Stop.

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Input rooftop area, rainfall and efficiency]
    B --> C[Validate values]
    C --> D[Calculate harvested volume V = A x R x C / 1000]
    D --> E[Input people and daily use per person]
    E --> F[Calculate annual water demand]
    F --> G[Calculate demand fulfilled percentage]
    G --> H[Display results and conservation measures]
    H --> I([Stop])
```

## Sample input

```text
Rooftop area: 100
Annual rainfall: 800
Collection efficiency: 0.8
Number of people: 4
Daily consumption per person: 100
```

## Sample output (key results)

```text
Potential rainwater harvested: 64.00 m^3 (64000.00 litres)
Annual water demand: 146.00 m^3 (146000.00 litres)
Demand fulfilled by harvesting: 43.84%
Estimated shortfall: 82.00 m^3 per year.
```

## Conclusion

The program estimates the amount of rainwater that can be harvested from a rooftop, calculates annual household water demand and determines the percentage of demand that can be met through rainwater harvesting. It encourages practical water-conservation measures.

---

## Important submission checklist

- [ ] Run all five Python files successfully.
- [ ] Install Matplotlib if you want the graphs to appear.
- [ ] Check that the README and all five program files are present.
- [ ] Create a public GitHub repository (or use the visibility required by your faculty).
- [ ] Upload the files to the repository.
- [ ] Copy the repository URL and submit it in Google Classroom.

**Academic note:** The sample inputs and outputs in this README are illustrative. Run the programs yourself and capture your own terminal output and graphs before submission.
