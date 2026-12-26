# Artificial Intelligence in ASEAN Agriculture

### Literature database, search strategy and code

![Studies](https://img.shields.io/badge/Included_studies-1%2C632-2a7f62)
![Period](https://img.shields.io/badge/Period-2019%E2%80%932026-blue)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Research articles (2019–2026) on AI, sensing, robotics and other digital tools in agriculture, covering the ten ASEAN states and Timor-Leste. This is the database for the review *Artificial Intelligence Applications and Opportunities Across the Diverse Agricultural Systems of ASEAN* (in preparation).

![On-farm studies by country, main task and year](figures/overview.png)

## At a glance

| | |
|---|---|
| **Included studies** | **1,632** (963 use AI/ML) |
| On-farm / post-harvest | 1,359 / 273 |
| Full text read / abstract only | 1,608 / 24 |
| Countries | Thailand 455 · Indonesia 441 · Malaysia 332 · Vietnam 213 · Philippines 86 · Singapore 41 · Myanmar 19 · Cambodia 19 · Laos 16 · Brunei 5 · Timor-Leste 1 · region-wide 29 |

*On-farm*: measured on living plants or animals, or in the field. *Post-harvest*: measured on harvested produce. The figure shows on-farm studies; the table counts all studies.

## Start here

| To | Open |
|---|---|
| Browse in Excel | [`SEA_AI_database_enhanced.xlsx`](database/SEA_AI_database_enhanced.xlsx) |
| Analyse the data | [`SEA_AI_database.csv`](database/SEA_AI_database.csv) |
| Import references | [`.ris`](database/SEA_AI_database.ris) or [`.bib`](database/SEA_AI_database.bib) |
| Look up a file or column | [Database guide](database/README.md) |
| Get the numbers behind the figures | [Figure data](figures/data/) |
| See the inclusion and labelling rules | [Rulebook](classification/RULEBOOK.md) |
| Repeat the search | [Search strategy](search-strategy/) |
| See or reuse the code | [Pipeline](pipeline/) |
| See the history | [Changelog](CHANGELOG.md) |

Example: on-farm rice studies in Vietnam that use AI.

```python
import pandas as pd

url = "https://raw.githubusercontent.com/WorasitSangjan/ASEAN-AI-Agriculture-Review/main/database/SEA_AI_database.csv"
df = pd.read_csv(url)
rice = df[(df["Stage"] == "On-farm") & (df["Uses AI/ML"] == "Yes")
          & (df["Crop / commodity"] == "Rice") & df["Country"].str.contains("Vietnam")]
print(rice[["Year", "Title", "DOI / link"]])
```

## Method

1. **Search** by topic and place name, by author country, and by post-harvest terms.
2. **Screen** titles and abstracts with the same rules for every country.
3. **Read** the full text to confirm the study site and record the details.
4. **Label** each study by country, crop, task, platform and AI use, then code it a second time.

The code for each step, and what was done by code, language models or people, is in the [pipeline](pipeline/).

**Included:** original research articles with a DOI, in an indexed journal, with a site or data in ASEAN or Timor-Leste, where a digital tool or its adoption is a main part.

**Not counted:** reviews, dataset papers and hardware descriptions. They are kept in separate files.

**Uses AI/ML** means machine learning or deep learning, including clustering. Linear regression, fuzzy control and fixed rules do not count.

## Limits

- Language models screened part of the records, read the papers and did the second coding. Check the original paper before you quote a number.
- The two codings agreed on 97% of AI labels, 97% of stage labels, 92% of countries and 72% of main tasks.
- "Not stated" means the abstract does not say. It does not mean "no".
- Scopus was searched only until May 2026.
- PDFs and abstracts are not included because they belong to the publishers.

## Team

**Worasit Sangjan** (corresponding author), **Sirapoom Peanusaha**, **Kittiphum Pawikhum**, **Ittipon Khuimphukhieo**

Found a mistake or a missing study? [Open an issue](https://github.com/WorasitSangjan/ASEAN-AI-Agriculture-Review/issues) or [send an email](mailto:worasitsangjan.ws@gmail.com).

## Citation and license

Cite the review once it is published. Until then, cite this repository ([`CITATION.cff`](CITATION.cff)). Data and search strategy: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
