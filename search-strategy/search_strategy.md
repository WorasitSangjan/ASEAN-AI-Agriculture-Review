# Literature Search Strategy

**Paper:** Artificial Intelligence Applications and Opportunities Across the Diverse Agricultural Systems of ASEAN
**Databases:** Web of Science Core Collection · Scopus · OpenAlex · Google Scholar (grey literature only)
**Originally generated:** 2026-04-16 · **Last updated:** 2026-11-23

---

## 1. Scope and Current Database Status

The review covers artificial intelligence (AI) and its enabling technologies in agriculture across the ten ASEAN member states and Timor-Leste: remote sensing (satellite and UAV), proximal and in-field sensing (IoT, handheld and close-range sensors), robotics and automation, and machine learning / deep learning (ML/DL). Studies must be conducted in, or directly about, an ASEAN country, and must address crop, horticulture, plantation, livestock, or aquaculture production.

The database was built from the following searches (all records were screened against the ASEAN + agriculture criteria in Section 4):

1. **Web of Science / Scopus export and hand-search (to May 2026):** Sets A–E below.
2. **OpenAlex (November 2026):** ASEAN-affiliated-author top-up (Set F) and a broader search of 2019–2026 journal articles and reviews (Set G).
3. **Google Scholar Labs (November 2026):** AI-assisted question search (Set H).
4. **Citation chasing (November 2026):** forward citations of included studies (Set I).
5. **CAB Abstracts (22 November 2026):** licensed database search via WSU Libraries (Set J).
6. **Web of Science Core Collection (22 November 2026):** Query 1 from `wos_scopus_queries.md` (Set K).
7. **IEEE Xplore (22 November 2026):** Set L.
8. **Pending:** Scopus (WSU has no subscription).

Current counts are reported in `README.md` and in the `summary` sheet of `SEA_AI_database_enhanced.xlsx`.

---

## 2. Search Sets

### Set A — Section 2.2: IoT and In-Field Sensing

Target: Low-cost IoT sensors, microcontrollers, weather/soil monitoring, and time-series data collection applied to agriculture in Southeast Asia.

**A1 — Core IoT + SEA** (Web of Science / Scopus)

```
TS = ("Internet of Things" OR "IoT" OR "wireless sensor" OR "smart sensor"
      OR "microcontroller" OR "Arduino" OR "Raspberry Pi" OR "LoRa"
      OR "MQTT" OR "edge computing" OR "in-field sensor")
AND TS = (agriculture OR farm* OR crop OR rice OR "soil monitoring"
          OR "irrigation" OR "precision agriculture")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR Myanmar OR Cambodia
          OR Laos OR Singapore OR Brunei)
```

> Expected yield: 60–120 records. Filter to 2018–2026.

---

**A2 — Low-cost sensing**

```
TS = ("low-cost sensor*" OR "affordable sensor*" OR "cheap sensor*"
      OR "low-power sensor*" OR "WSN" OR "wireless sensor network")
AND TS = (agriculture OR "crop monitoring" OR "soil moisture"
          OR "weather station" OR "microclimate")
AND TS = ("developing countr*" OR "smallholder*" OR "Southeast Asia"
          OR Indonesia OR Vietnam OR Thailand OR Malaysia)
```

> Expected yield: 30–60 records.

---

**A3 — Smart greenhouse / controlled environment IoT in SEA**

```
TS = ("smart greenhouse" OR "greenhouse automation" OR "controlled environment"
      OR "hydroponic*" OR "vertical farm*" OR "indoor farm*")
AND TS = ("Internet of Things" OR IoT OR sensor OR Arduino OR "Raspberry Pi")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR Myanmar OR Singapore)
```

> Expected yield: 40–80 records. Much of this will also support Section 3.2.

---

### Set B — Section 2.3: Robotics and Automation

Target: Agricultural robots, automated sprayers, harvest robots, and mechanization for tropical/SEA crops.

**B1 — Agricultural robots in SEA / tropical crops**

```
TS = (robot* OR "autonomous vehicle" OR "unmanned ground vehicle" OR UGV
      OR "automated sprayer" OR "harvest robot*" OR "picking robot*"
      OR "agricultural mechanization" OR "farm automation")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "tropical crop*"
          OR rice OR "oil palm" OR sugarcane OR durian OR mango
          OR banana OR rubber OR cassava)
```

> Expected yield: 40–70 records. Filter 2018–2026.

---

**B2 — Small-scale mechanization** *(early searches only; drone-sprayer studies are out of scope)*

```
TS = ("low-cost robot*" OR "affordable robot*" OR "simple robot*"
      OR "small-scale mechanization" OR "mini tractor" OR "power tiller"
      OR "drone sprayer" OR "UAV sprayer")
AND TS = ("smallholder*" OR "small farm*" OR "developing countr*"
          OR "Southeast Asia" OR Indonesia OR Vietnam OR Thailand)
```

> Expected yield: 20–40 records.

---

### Set C — Section 2.4: AI Models and Data Analytics

Target: Lightweight ML/DL models, TensorFlow Lite, edge AI, mobile-deployable models, and open-source AI tools applied to agriculture in SEA.

**C1 — Lightweight / edge AI for agriculture in SEA**

```
TS = ("TensorFlow Lite" OR "edge AI" OR "edge computing" OR "on-device"
      OR "lightweight model*" OR "model compression" OR "pruning"
      OR "quantization" OR "mobile deep learning" OR "MobileNet"
      OR "EfficientNet" OR "YOLO" OR "YOLOv*")
AND TS = (agriculture OR farm* OR crop OR "plant disease" OR "pest detect*"
          OR "yield predict*" OR "crop classif*")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "developing countr*"
          OR "low-resource" OR "resource-constrained")
```

> Expected yield: 30–60 records.

---

**C2 — Decision support systems and mobile AI tools for farmers**

```
TS = ("decision support system*" OR "DSS" OR "advisory system*"
      OR "mobile application" OR "smartphone app*" OR "farmer app*"
      OR "digital advisory" OR "AI advisory")
AND TS = (agriculture OR farm* OR crop OR rice OR "pest management"
          OR "disease management" OR "fertilizer" OR "irrigation")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "developing countr*"
          OR smallholder*)
```

> Expected yield: 40–80 records.

---

**C3 — Open-source ML/DL platforms in agricultural research (SEA-focused)**

```
TS = ("open-source" OR "open source" OR GitHub OR "Google Earth Engine"
      OR "OpenDroneMap" OR "BreedBase" OR "FieldBook"
      OR "scikit-learn" OR "PyTorch" OR "Keras" OR "R package")
AND TS = (agriculture OR "crop monitoring" OR phenotyp* OR "remote sensing"
          OR "yield estimation" OR "disease detection")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "developing countr*")
```

> Expected yield: 20–50 records.

---

### Set D — Sections 3.1 & 3.2: HTP and Controlled Environments *(optional top-up)*

Run these only if additional coverage is needed after Sections 3.1–3.2 are finalised.

**D1 — HTP / plant phenotyping in SEA**

```
TS = ("high-throughput phenotyp*" OR "HTP" OR "plant phenotyp*"
      OR "UAV phenotyp*" OR "field phenotyp*" OR "image-based phenotyp*")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR Myanmar OR "tropical crop*")
```

> Expected yield: 15–30 records.

---

**D2 — AI in controlled environment agriculture in SEA**

```
TS = ("controlled environment agriculture" OR "plant factory"
      OR "greenhouse" OR "hydroponic*" OR "aeroponic*"
      OR "vertical farm*" OR "indoor cultivation")
AND TS = ("machine learning" OR "deep learning" OR "artificial intelligence"
          OR "computer vision" OR "image processing" OR IoT OR sensor)
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR Singapore)
```

> Expected yield: 30–60 records. Will overlap with Search Set A3.

---

### Set E — Sections 4 & 5: Practical Adoption and Pathways

Target: Technology adoption, barriers to digital agriculture, service models, policy frameworks, and lessons from other developing regions.

**E1 — Technology adoption barriers in SEA agriculture**

```
TS = ("technology adoption" OR "digital adoption" OR "ICT adoption"
      OR "precision agriculture adoption" OR "AI adoption"
      OR "barrier*" OR "challenge*" OR "obstacle*")
AND TS = (agriculture OR farm* OR "smallholder*" OR "small farm*"
          OR "rural farmer*")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR Myanmar OR "developing countr*")
```

> Expected yield: 50–100 records. Central for Section 5.1.

---

**E2 — Service-based and cooperative models** *(early searches only)*

```
TS = ("UAV-as-a-service" OR "drone service*" OR "drone hire"
      OR "IoT cooperative*" OR "shared service*" OR "pay-per-use"
      OR "agricultural service provider*" OR "custom hiring centre"
      OR "precision agriculture service*")
AND TS = (agriculture OR farm* OR rice OR "oil palm" OR sugarcane
          OR "smallholder*")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "developing countr*")
```

> Expected yield: 20–40 records. Central for Section 5.2.

---

**E3 — Policy and capacity building for digital agriculture in developing countries**

```
TS = ("digital agriculture polic*" OR "agricultural digital transformation"
      OR "capacity building" OR "farmer training" OR "extension service*"
      OR "digital literacy" OR "e-agriculture" OR "agri-digital")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "developing countr*"
          OR "low-income countr*" OR ASEAN)
```

> Expected yield: 40–80 records. Supports Sections 5.2, 5.3, and 6.3.

---

**E4 — Lessons from other developing regions** *(background only; non-ASEAN results are not added to the database)*

```
TS = ("smallholder*" AND ("digital technology" OR "mobile technology"
      OR "precision agriculture" OR "AI" OR "machine learning"))
AND TS = ("sub-Saharan Africa" OR "South Asia" OR "Latin America"
          OR India OR "East Africa" OR "West Africa")
AND TS = (adoption OR "success factor*" OR "lesson*" OR "scale up"
          OR "transferable" OR "replicabl*")
```

> Expected yield: 30–60 records. Provides comparative cases for Section 5.5.

---

### Set F — OpenAlex top-up (November 2026)

OpenAlex was searched with `search=<terms>` (title, abstract, and full text) and the filter `authorships.countries:ID|VN|TH|MY|PH|MM|KH|LA|SG|BN|TL`, retrieving the top-ranked records per query:

| Domain | Query terms |
|---|---|
| Remote sensing | uav rice · sentinel rice mapping · uav crop monitoring machine learning · sugarcane cassava remote sensing · rubber durian remote sensing · remote sensing rice cambodia · remote sensing agriculture myanmar · uav machine learning malaysia crop · hyperspectral plant nutrient |
| ML / DL | oil palm deep learning · crop yield machine learning · deep learning rice vietnam · deep learning crop thailand · machine learning crop indonesia · machine learning agriculture philippines · machine learning agriculture laos · machine learning rice myanmar · machine learning agriculture cambodia · deep learning disease philippines crop · yolo fruit detection · vertical farm machine learning singapore |
| IoT / proximal sensing | iot smart agriculture · iot agriculture indonesia · iot farm thailand · iot agriculture vietnam · iot agriculture malaysia · smart irrigation sensor philippines |
| Robotics | agricultural robot · oil palm harvesting robot · agricultural robot thailand |

Records were kept only if they (i) were journal articles or reviews published 2019–2026 with a DOI, (ii) were not already in the database (DOI or normalised-title match), (iii) had a title indicating both an agricultural subject and a sensing, robotics, or AI method, and (iv) either named an ASEAN location in the title or had exclusively ASEAN author affiliations (the `Source` column records which). Candidates were then screened manually by title; drone-spraying studies, price forecasting, fisheries, forestry, generic or bibliometric reviews, and duplicates were excluded and are listed in `SEA_AI_excluded_records.csv`.

---

### Set G — OpenAlex broad search (November 2026)

Each query was run twice through OpenAlex `search` (title, abstract, and full text), retrieving the top 200 records per run:

1. with `authorships.countries:ID|VN|TH|MY|PH|MM|KH|LA|SG|BN|TL` and `publication_year:>2018`;
2. with the same country filter plus `countries_distinct_count:1`, which identifies papers whose authors are all affiliated in a single ASEAN country.

| Domain | Query terms |
|---|---|
| Remote sensing | rice remote sensing · oil palm remote sensing · uav drone agriculture · satellite crop mapping classification · crop mapping satellite · crop yield estimation satellite · sugarcane cassava maize monitoring · rubber plantation mapping |
| ML / DL | deep learning agriculture · machine learning agriculture · plant disease detection · rice disease detection · fruit ripeness detection · weed pest detection · crop yield prediction · soil nutrient machine learning |
| IoT / proximal sensing | internet of things agriculture · smart irrigation system · hydroponic greenhouse monitoring · wireless sensor network farm · shrimp aquaculture monitoring · livestock poultry monitoring |
| Robotics | agricultural robot · harvesting robot automation · unmanned ground vehicle plantation |
| Phenotyping / adoption | plant phenotyping hyperspectral · precision agriculture adoption |

Automated title screening kept records that were journal articles or reviews published 2019–2026 with a DOI, that were not already in the database, whose title named both an agricultural subject and a sensing, robotics, or AI method, and that did not match off-scope terms (forestry, health, laboratory diagnostics, markets, and similar).

- **Title names an ASEAN location:** screened manually by title. Included records were added to `SEA_AI_database.csv`; rejected records were added to `SEA_AI_excluded_records.csv`.
- **ASEAN-only author affiliations but no location named:** placed in `SEA_AI_candidates.csv`. They will be included only after the study site and venue are confirmed, preferably by matching them against the Web of Science and Scopus exports.

---

### Set H — Google Scholar Labs (November 2026)

Google Scholar Labs (scholar.google.com/scholar_labs) was given nine research questions, each in the form "Which peer-reviewed studies (2019–2026) … in Southeast Asian countries?". The questions covered: robotics and automated harvesting; IoT and sensor systems; deep-learning detection of diseases, pests, and weeds; UAV imagery with ML; satellite imagery with ML/DL; AI for livestock and aquaculture; Cambodia, Laos, Myanmar, Brunei, and Timor-Leste; fruit ripeness and grading; and adoption and policy. Two to three pages of results were collected per question (220 unique results).

Each result was matched against the database by normalised title. The DOI was taken from the publisher URL where possible. Each result was then assigned one decision:

- **Include:** the title names an ASEAN location, the paper is in an established journal, and the DOI resolves.
- **Candidate:** verify the study site, venue, and DOI.
- **Exclude:** preprint, thesis, book, or repository record, or off-scope or non-ASEAN.

All decisions are recorded in `SEA_AI_scholar_labs_results.csv`. Because Scholar Labs ranking is AI-driven and cannot be reproduced exactly, this set is reported as a supplementary search, not a primary database search.

---

### Set I — Citation chasing (November 2026)

Forward citation chasing ("who cited this?") was run in OpenAlex with the `cites:` filter for 95 included studies, in 16 batches of up to six seed studies. Up to 200 citing works were retrieved per batch. Citing works were screened by title using the Section 4 criteria:

- 37 named an ASEAN location in the title and fell within scope. They were added to the database with `Found via = Citation chasing`.
- 34 were relevant but did not name a location. They were added to `SEA_AI_candidates.csv`.

Out-of-scope citing works were not recorded individually, for example land use, forestry, hydrology, mechanisation economics, or drone spraying. Backward chasing (checking reference lists) of the early-search studies has not yet been done.

---

### Set J — CAB Abstracts (CABI Digital Library, searched 22 November 2026)

The search ran through Advanced Search in CABI Digital Library, using WSU Libraries subscription access. Both search rows used the **Title, Abstract, Indexing Terms** (`tiabin`) field, and the date filter was set to 2019–2026.

```
Row 1: ("machine learning" OR "deep learning" OR "neural network*" OR "computer vision" OR "artificial intelligence" OR "remote sensing" OR satellite* OR sentinel OR landsat OR UAV* OR drone* OR "unmanned aerial" OR hyperspectral OR multispectral OR "internet of things" OR IoT OR "wireless sensor*" OR "smart farm*" OR "precision agricultur*" OR robot*) AND (Indonesia OR Vietnam OR "Viet Nam" OR Thailand OR Malaysia OR Philippines OR Myanmar OR Cambodia OR Laos OR Singapore OR Brunei OR "Timor-Leste" OR "Southeast Asia" OR ASEAN OR Mekong)
AND
Row 2: agricultur* OR crop* OR farm* OR rice OR paddy OR "oil palm" OR sugarcane OR cassava OR maize OR rubber OR durian OR coffee OR cocoa OR banana OR fruit* OR orchard* OR plantation* OR livestock OR poultry OR aquacultur* OR shrimp OR greenhouse* OR hydroponic* OR horticultur*
```

**Hits:** 2,490 abstract records. The results pages show at most 2,000 records, so records were collected from the full list and then year by year. In total, 2,431 unique records (98%) were retrieved, each with title, authors, source and abstract preview.

**Screening** (`SEA_AI_cab_abstracts_results.csv`, workbook sheet `CAB Abstracts log`):

| Decision | Records |
|---|---|
| Excl: no AI/sensing/robotics method in title or abstract | 642 |
| Excl: not journal article (Conference paper) | 628 |
| Candidate: no ASEAN location in title/abstract preview | 247 |
| Excl: not agriculture | 202 |
| Included | 145 |
| Excl: outside 2019-2026 | 86 |
| Excl: off-scope topic (forest, hazards, land use, health, markets) | 84 |
| Include: ASEAN location in title | 83 |
| Excluded | 72 |
| Include: ASEAN location in abstract | 67 |
| Excl: not journal article (unknown) | 60 |
| Candidate | 50 |
| Excl: off-scope topic at title review (forestry, land use, hazards, health, economics, chemistry) | 48 |
| Excl: drone spraying | 10 |
| Excl: not journal article (Book) | 3 |
| Excl: not journal article (Report) | 2 |
| Excl: not journal article (Preprint) | 1 |
| Excl: not journal article (Miscellaneous) | 1 |

Studies were included only if they were journal articles published 2019–2026 that mention an AI, sensing or robotics method and an agricultural subject in the title or abstract preview, name an ASEAN location in the title or abstract, and passed a manual title review that removed forestry, land-use, hazard, health, economics and chemistry papers. Existing candidates whose CAB abstract names an ASEAN location were moved to the database.

---

### Set K — Web of Science Core Collection (searched 22 November 2026)

Query 1 from `wos_scopus_queries.md` was run in Advanced Search, with access through WSU Libraries. It returned **3,386 results** (2019–2026; Article or Review; English). All results were exported as Full Record tab-delimited files (`exports_2026-11/WoS_Q1_*.txt`).

Each record was matched to the database by DOI or normalised title. New records were then screened with automated rules:

1. Agricultural subject in the title.
2. AI, sensing or robotics method in the title or abstract.
3. No off-scope topic in the title (forestry, land use, hazards, health, genetics or microbiology, economics, markets, energy).
4. ASEAN location in the title or abstract, with no non-ASEAN site named.
5. Drone-spraying studies excluded.

Existing candidates whose Web of Science abstract names an ASEAN location were moved into the database.

| Decision | Records |
|---|---|
| Excl: off-scope topic (title) | 1526 |
| Excl: agriculture not the subject (title) | 558 |
| Included | 346 |
| Include: ASEAN location in abstract | 191 |
| Excl: no AI/sensing/robotics method in title/abstract | 182 |
| Excluded | 159 |
| Include: ASEAN location in title | 155 |
| Candidate verified -> Included | 129 |
| Candidate: ASEAN and non-ASEAN sites in abstract | 57 |
| Candidate: ASEAN-affiliated authors, site not named | 44 |
| Excl: non-ASEAN study site | 29 |
| Candidate | 6 |
| Excl: drone spraying | 4 |

---

### Set L — IEEE Xplore (searched 22 November 2026)

The search ran through WSU Libraries access, limited to journals and 2019–2026, with Boolean matching on all metadata. The full combined query did not return results (the search timed out), so it was run as four shorter searches. Technology terms were left out of the queries because IEEE content is already engineering, AI and sensing; they were applied at screening instead.

| Search | Query | Hits |
|---|---|---|
| A1 | (agriculture OR crop OR farm OR rice OR "oil palm") AND (Indonesia OR Vietnam OR Thailand OR Malaysia OR Philippines) | 517 |
| A2 | (agriculture OR crop OR farm OR rice OR "oil palm") AND (Myanmar OR Cambodia OR Laos OR Singapore OR Brunei OR "Southeast Asia") | 251 |
| B1 | (paddy OR plantation OR livestock OR aquaculture OR fruit) AND (Indonesia OR Vietnam OR Thailand OR Malaysia OR Philippines) | 110 |
| B2 | (paddy OR plantation OR livestock OR aquaculture OR fruit) AND (Myanmar OR Cambodia OR Laos OR Singapore OR Brunei OR "Southeast Asia") | 14 |
| **Unique records** | | **785** |

Records were screened with the same automated rules as Set K, extended to exclude energy and power-system titles (wind, solar and photovoltaic "farms", grids, batteries).

| Decision | Records |
|---|---|
| Excl: agriculture not the subject (title) | 358 |
| Excl: off-scope topic (title: energy, grid, hazards, markets, etc.) | 259 |
| Candidate: site not named in title/abstract | 101 |
| Included | 26 |
| Excl: no AI/sensing/robotics method | 26 |
| Candidate | 9 |
| Include: ASEAN location in title | 2 |
| Excluded | 2 |
| Excl: drone spraying | 1 |
| Excl: non-ASEAN study site | 1 |

---

## 3. Execution Guidance

### Recommended database order

1. **Web of Science Core Collection** — primary (same source as existing database)
2. **Scopus** — run the same queries; cross-check for new titles not in WoS
3. **Google Scholar** — use for grey literature, reports, and policy documents (Sets E3, E4)

### Filters to apply in WoS / Scopus

- Publication year: 2019–2026
- Language: English
- Document types: Article, Review, Conference Paper (exclude Book Chapter unless key)
- After export: screen by title/abstract against the criteria in Section 4

### Estimated new papers (after deduplication and screening)

| Search Set | Topic | Estimated new SEA papers |
|---|---|---|
| A (IoT) | In-field sensing | 40–70 |
| B (Robotics) | Agricultural robots | 20–40 |
| C (AI Models) | Lightweight/edge AI | 30–60 |
| D (HTP/Greenhouse) | Phenotyping *(optional)* | 15–30 |
| E (Adoption) | Barriers & pathways | 50–90 |
| **Total** | | **~155–290** |

### Priority by team member

| Author | Priority sets | Sections |
|---|---|---|
| Worasit | A1, A2, C1, C2 | 2.2, 2.4 |
| Sirapoom | E1, E2, E3 | 5.1–5.3 |
| Kittiphum | B1, B2 | 2.3 |
| Ittipon | D1, D2 *(if needed)* | 3.1–3.2 |

### Adding results to the database

Export new WoS/Scopus results as `.xlsx` or `.csv`. Screen against Section 4, then add included records to `SEA_AI_database.csv` and excluded records (with a reason) to `SEA_AI_excluded_records.csv`, using the same column structure. Fill in: `Article Title`, `Full author list`, `First Author(s) & Year`, `DOI Link`, `Application/Technology`, `Country(ies)`, `is_ag`, `SEA_status`, `Domain`, `Section_relevance`, `In_manuscript`, `Scope_status`, and `Source`.

---

## 4. Screening Criteria (applied to all records)

| Criterion | Included | Excluded (`Exclusion_reason`) |
|---|---|---|
| Geography | Study conducted in, or directly about, one or more ASEAN countries | `Non-ASEAN study` (includes global background references) |
| Subject | Crop, horticulture, plantation, livestock, or aquaculture production | `Not agriculture` (forest, mangrove, peatland, general land use, hazards, water resources) |
| Technology | Remote sensing, proximal/in-field sensing, robotics/automation, ML/DL, or their adoption | Off-scope at title screening; `Drone spraying (outside review scope)` |
| Uniqueness | One record per study | `Duplicate record` (same DOI or title) |
| Period | Published 2019–2026 | Published before 2019 |
| Traceability | Verifiable publication (DOI, or Web of Science / CAB Abstracts record) | Unverified records are flagged `REVIEW` until a source is found |

Excluded records are retained in `SEA_AI_excluded_records.csv` so the screening trail can be reported (e.g., in a PRISMA diagram). Some excluded records are still cited in the manuscript as background; this is flagged by `Cited in manuscript = Yes`.

**Citation and scope audit (23 Nov 2026).** All included records were verified against OpenAlex, Crossref, Web of Science and CAB Abstracts, and given an APA 7 citation and a working DOI or database link. A manual title and abstract review moved 100 records to the excluded file. Their reasons are prefixed `Removed at citation/scope audit` (not agriculture, no digital/sensing/AI component, forestry/ecology, not ASEAN-specific, land-use change, drone spraying, duplicate, pre-2019). Borderline studies remain included and are flagged in the `Scope check` column.

**Classification of included studies (23 Nov 2026).** Each included study was tagged for country, crop, study type, main task, platform/sensor, method, scale, evidence base, multi-season and multi-site data, farm context, cost aspect and open data/code. Tags were first assigned from the title and abstract by keyword rules, then every record was checked and corrected by hand. A random 45-record check found the main task correct in about 87% of records. "Not stated" means the title and abstract do not say, not that the paper lacks it. Counts from these columns are approximate until the full texts are read.
