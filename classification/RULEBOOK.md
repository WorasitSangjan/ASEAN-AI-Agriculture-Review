# Rulebook

How studies were included and labelled. Decisions use the full text; the title and abstract are used only when the full text is not available.

## Part A. Filter rules (a study must pass all)
| Rule | Keep | Leave out |
|---|---|---|
| F1 Source | Journal article with a DOI, in Web of Science, the OpenAlex core list or DOAJ | Conference papers, books, preprints, theses |
| F2 Year | Published 2019 to 2026 (online date) | Before 2019 |
| F3 Type | Original research with its own method, data or analysis | Reviews; papers that only describe a dataset, a device or a lab protocol, with no test of it |
| F4 Place | The study site, samples or data are from an ASEAN country or Timor-Leste | Foreign site; generic public data; simulation with no ASEAN data; site not stated and team mainly from outside ASEAN. If the site is not stated but an ASEAN team did its own lab or field work, keep |
| F5 Farming | Crops, orchards, plantations, livestock, aquaculture, seaweed, mushrooms, or handling of their fresh produce. Mapping counts only when a farmed crop, farmland or ponds are a main subject. Soil, drought, weather and evapotranspiration studies count when the authors state a farming use | Natural forest, mangrove, peatland, urban land, general land cover, or water resources with no farming use; market prices, exports and retail demand; industrial processing |
| F6 Technology | Remote sensing, sensors or spectroscopy, imaging, IoT, robotics or automation, machine learning, digital advisory or decision-support tools, or farmers' adoption of these, as a MAIN part of the study | Agronomy, chemistry, genetics, economics or materials studies where no such tool is used, including studies based only on a crop or process model |
| F7 Topic exclusions | | Drone-spraying studies with no sensing, imaging or algorithm that decides where, when or how much to spray (spray trials, nozzle or sprayer comparisons, spray hardware). Sensor- or AI-guided spraying and studies of farmers' adoption of drones are kept; origin, species or authenticity tests of produce (variety or purity of seed is kept); processed food (milled grain, dried whole produce and raw latex count as primary produce and are kept); pesticide, urea or heavy-metal residue tests; drying-curve modelling with no monitoring or control |
| F8 Unique | One record per study | Same DOI or title |

## Part B. Labels
**Stage.** `onfarm`: measured on the living plant or animal, in the field, pond, barn, greenhouse or nursery, on soil or water, on seed or planting material, or used to decide when to harvest. `post`: measured on harvested produce.

**AI.** `yes`: the study itself trains or applies machine learning or deep learning, including clustering (k-means and similar), random forest, SVM, neural networks, boosting, genetic programming. `no`: only linear, stepwise or partial least squares regression, PCA, discriminant analysis, ANOVA, index thresholds, crop or process models, fuzzy or rule-based control, or optimisation heuristics.

**Main task.** Choose the ONE task that the study's main result answers, not the tool used. If two fit, use the first in this order:
1. `robotics` a machine that moves, picks, seeds, taps or navigates is the main output
2. `adoption` farmers' uptake, attitudes, economics or policy of digital tools
3. `weeds` weed detection or control
4. `disease` disease, pest or pest-insect detection, risk or severity in CROPS
5. `animals` any monitoring, feeding, health, growth or water quality for livestock, fish, shrimp, seaweed, bees
6. `quality` ripeness, maturity, grading, composition or freshness of produce
7. `counting` detecting or counting trees, fruit or plants
8. `yield` yield, production or harvest-date estimation
9. `mapping` where crops, plantations, ponds or cropping patterns are, and how they change
10. `water` irrigation, water stress, drought, flood, evapotranspiration
11. `soil` soil properties, salinity, fertility, plant nutrient or chlorophyll status, fertiliser
12. `growth` plant growth, biomass, carbon, leaf area, phenotyping, traits, photosynthesis
13. `climate` land suitability, climate impact, land degradation
14. `smartfarm` monitoring or control of a farm, greenhouse or hydroponic system as a whole
15. `other`

**Study type.** `technical`: proposes or builds a method, model, device or system and tests it. `applied`: uses existing tools to answer a farming, environmental or biological question. `adoption`: studies people, economics or policy.

**Platform.** All that supplied data used in the study: `satellite`, `uav`, `iot` (in-place sensors, loggers, sensor networks), `camera` (ground, phone or fixed camera images), `spectro` (ground or lab spectroscopy or hyperspectral, e-nose, acoustic, RF), `robot`, `lidar`, `survey` (questionnaire, interviews, farm records), `weather` (station or gridded climate data), `gis`, `none`.

**Crop.** `rice, maize, cassava, oil palm, rubber, sugarcane, coffee, cocoa, tea, coconut, durian, mango, banana, other fruit, vegetables, aquaculture, livestock, other crop`; `multiple` if three or more with no main one; `none` if not tied to a crop.

**Country.** Where the site or data are, not where the authors work. Four or more countries = region-wide.

## Part C. How the labels were checked

For studies coded twice, the code assigned initial labels and a second automated pass used the full-text notes. A third automated pass settled disagreements on main task and study type. The comparison script measured agreement between the first two rounds.

| Label | Agreement | Kappa |
|---|---|---|
| Uses AI/ML | 97% | 0.94 |
| Stage | 97% | 0.89 |
| Country | 92% | 0.90 |
| Main task | 72% | 0.69 |

Both codings are in [`second_coding.csv`](second_coding.csv).

- The 223 studies added after the second coding were labelled once, from the full text.
- The researchers plan to check a random sample of 100 papers.
- Every study that failed a rule was read again before it was moved out.
