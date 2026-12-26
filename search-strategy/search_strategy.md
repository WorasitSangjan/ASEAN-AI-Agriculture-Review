# Search strategy

Last updated: 25 December 2026

## 1. Overview

The search covers remote sensing, field sensors and IoT, robotics, machine learning and plant phenotyping in the agriculture of the ten ASEAN states and Timor-Leste, from 2019 to 2026.

| Set | Source | Date | Records |
|---|---|---|---|
| A–E | Web of Science, Scopus and hand search ([queries](early_queries.md)) | Until May 2026 | Not recorded |
| F, G | OpenAlex | November 2026 | Top results per query |
| H | Google Scholar Labs | November 2026 | 217 |
| I | Citation chasing (OpenAlex) | November 2026 | 71 relevant |
| J | CAB Abstracts | 22 November 2026 | 2,431 |
| K | Web of Science, Query 1 (place name) | 22 November 2026 | 3,386 |
| L | IEEE Xplore | 22 November 2026 | 785 |
| M | Web of Science, Query 2 (author country) | December 2026 | 8,471 |
| N | Web of Science, Query 3 (post-harvest) | 23 December 2026 | 2,707 |

An OpenAlex search by author country was also run in December 2026. Scopus was not searched again because the team had no access. The Web of Science queries are in [`wos_scopus_queries.md`](wos_scopus_queries.md).

## 2. Details

### F. OpenAlex, first search

Top results for each query, limited to authors based in an ASEAN country.

| Domain | Query terms |
|---|---|
| Remote sensing | uav rice · sentinel rice mapping · uav crop monitoring machine learning · sugarcane cassava remote sensing · rubber durian remote sensing · remote sensing rice cambodia · remote sensing agriculture myanmar · uav machine learning malaysia crop · hyperspectral plant nutrient |
| ML / DL | oil palm deep learning · crop yield machine learning · deep learning rice vietnam · deep learning crop thailand · machine learning crop indonesia · machine learning agriculture philippines · machine learning agriculture laos · machine learning rice myanmar · machine learning agriculture cambodia · deep learning disease philippines crop · yolo fruit detection · vertical farm machine learning singapore |
| IoT / proximal sensing | iot smart agriculture · iot agriculture indonesia · iot farm thailand · iot agriculture vietnam · iot agriculture malaysia · smart irrigation sensor philippines |
| Robotics | agricultural robot · oil palm harvesting robot · agricultural robot thailand |

### G. OpenAlex, broad search

The top 200 results for each query, run twice: for any author based in an ASEAN country, and for papers whose authors are all in one ASEAN country.

| Domain | Query terms |
|---|---|
| Remote sensing | rice remote sensing · oil palm remote sensing · uav drone agriculture · satellite crop mapping classification · crop mapping satellite · crop yield estimation satellite · sugarcane cassava maize monitoring · rubber plantation mapping |
| ML / DL | deep learning agriculture · machine learning agriculture · plant disease detection · rice disease detection · fruit ripeness detection · weed pest detection · crop yield prediction · soil nutrient machine learning |
| IoT / proximal sensing | internet of things agriculture · smart irrigation system · hydroponic greenhouse monitoring · wireless sensor network farm · shrimp aquaculture monitoring · livestock poultry monitoring |
| Robotics | agricultural robot · harvesting robot automation · unmanned ground vehicle plantation |
| Phenotyping / adoption | plant phenotyping hyperspectral · precision agriculture adoption |

### H. Google Scholar Labs

Nine questions of the form "Which peer-reviewed studies (2019–2026) … in Southeast Asian countries?". They covered robotics, IoT, disease and pest detection, drones, satellites, livestock and aquaculture, the smaller countries, fruit quality, and adoption. The ranking cannot be repeated exactly, so this search only supplements the others.

### I. Citation chasing

Papers citing 95 included studies, found in OpenAlex. Of these, 37 were in scope and named an ASEAN place, and 34 did not name a place. Reference lists were not searched.

### J. CAB Abstracts

Title, abstract and indexing terms, 2019–2026. Of 2,490 results, 2,431 could be retrieved.

```
Row 1: ("machine learning" OR "deep learning" OR "neural network*" OR "computer vision" OR "artificial intelligence" OR "remote sensing" OR satellite* OR sentinel OR landsat OR UAV* OR drone* OR "unmanned aerial" OR hyperspectral OR multispectral OR "internet of things" OR IoT OR "wireless sensor*" OR "smart farm*" OR "precision agricultur*" OR robot*) AND (Indonesia OR Vietnam OR "Viet Nam" OR Thailand OR Malaysia OR Philippines OR Myanmar OR Cambodia OR Laos OR Singapore OR Brunei OR "Timor-Leste" OR "Southeast Asia" OR ASEAN OR Mekong)
AND
Row 2: agricultur* OR crop* OR farm* OR rice OR paddy OR "oil palm" OR sugarcane OR cassava OR maize OR rubber OR durian OR coffee OR cocoa OR banana OR fruit* OR orchard* OR plantation* OR livestock OR poultry OR aquacultur* OR shrimp OR greenhouse* OR hydroponic* OR horticultur*
```

### K. Web of Science, Query 1

Place name in the title, abstract or keywords.

### L. IEEE Xplore

Journals only, 2019–2026. The full query timed out, so it was split into four. Technology terms were applied at screening.

| Search | Query | Hits |
|---|---|---|
| A1 | (agriculture OR crop OR farm OR rice OR "oil palm") AND (Indonesia OR Vietnam OR Thailand OR Malaysia OR Philippines) | 517 |
| A2 | (agriculture OR crop OR farm OR rice OR "oil palm") AND (Myanmar OR Cambodia OR Laos OR Singapore OR Brunei OR "Southeast Asia") | 251 |
| B1 | (paddy OR plantation OR livestock OR aquaculture OR fruit) AND (Indonesia OR Vietnam OR Thailand OR Malaysia OR Philippines) | 110 |
| B2 | (paddy OR plantation OR livestock OR aquaculture OR fruit) AND (Myanmar OR Cambodia OR Laos OR Singapore OR Brunei OR "Southeast Asia") | 14 |
| **Unique records** | | **785** |

### M. Web of Science, Query 2

The same topic terms, with an author based in one of the 11 countries. Of 8,471 records, 7,849 were unique.

### N. Web of Science, Query 3

Post-harvest terms. The study site was confirmed in the full text.

Screening decisions for sets H and J to N are in [`database/search_logs/`](../database/search_logs/).

## 3. Screening

All records were screened with the same rules, given in the [rulebook](../classification/RULEBOOK.md):

| Rule | Included |
|---|---|
| Place | Study site or data in ASEAN or Timor-Leste |
| Subject | Crops, orchards, plantations, livestock, aquaculture or fresh produce |
| Technology | Sensing, imaging, IoT, robotics, machine learning or digital advice, or its adoption, as a main part |
| Type | Original research article with a DOI, in an indexed journal |
| Year | 2019 to 2026 |

**First filter for sets J, K and L.** New records went through keyword rules before they were checked by title and abstract. A record passed when it had:

1. an agricultural subject in the title (set J: title or abstract preview);
2. an AI, sensing or robotics method in the title or abstract;
3. no off-scope topic in the title, such as forestry, land use, hazards, health, economics or energy;
4. an ASEAN place in the title or abstract, and no site outside ASEAN.

Drone-spraying studies were removed at this step. Later, those guided by sensing or an algorithm were allowed (rule F7 in the rulebook). Records that passed all rules except the place name went to the candidates file.

**Sets M and N.** Researchers set the screening rules for the [author-country search](../pipeline/prompts/screening_author_country.md) and the [post-harvest search](../pipeline/prompts/screening_postharvest.md). The code first selected 848 records from set N using keyword filters. Automated screening then applied the researchers’ rules to the titles and abstracts of those records and all records in set M. Papers that passed were kept only after the full text confirmed the study site.

The keyword rules are in [`03_screen_records.py`](../pipeline/03_screen_records.py). Excluded records and their reasons are in [`SEA_AI_excluded_records.csv`](../database/SEA_AI_excluded_records.csv).
