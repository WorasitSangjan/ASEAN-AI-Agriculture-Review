# Artificial Intelligence in ASEAN Agriculture

### Screened literature database and search strategy

![Studies](https://img.shields.io/badge/Included_studies-1%2C015-2a7f62)
![Period](https://img.shields.io/badge/Period-2019%E2%80%932026-blue)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
![Code](https://img.shields.io/badge/Code-Python_3.9%2B-3776ab)
![Data](https://img.shields.io/badge/Data-Frictionless_package-orange)
![Journal](https://img.shields.io/badge/Journal-Coming_Soon!-green)
![Status](https://img.shields.io/badge/Status-In_preparation-yellow)

Database behind the review *Artificial Intelligence Applications and Opportunities Across the Diverse Agricultural Systems of ASEAN* (in preparation). It lists peer-reviewed studies (2019–2026) of AI and enabling technologies in agriculture in the ten ASEAN states and Timor-Leste, with the search logs and screening trail.

![Overview of the included studies: country shares, ASEAN map, studies per year, study type and spatial scale](figures/overview.png)

*Included studies by country (a, b), publication year (c), study type (d) and spatial scale (e). Teal = uses AI/ML, amber = does not. A multi-country study counts once per country.*

## At a glance

| | |
|---|---|
| **Included studies** | **1,015** (500 use AI/ML) |
| Full text read / abstract only | 990 / 25 |
| Countries | Indonesia 294 · Thailand 205 · Malaysia 181 · Vietnam 175 · Philippines 72 · Myanmar 22 · Cambodia 14 · Laos 12 · Singapore 6 · Brunei 5 · Timor-Leste 2 · region-wide 74 |
| Main domains | Remote sensing 509 · ML/DL 477 · IoT / proximal sensing 191 · Adoption 91 · Robotics 68 · Phenotyping 20 · Other 43 |
| Excluded (with reasons) | 433 |
| Candidates still to verify | 1,237 |

A study can belong to more than one domain, so domain counts add to more than 1,015.

## Scope and method

**Included:** a study done in, or directly about, an ASEAN state or Timor-Leste that addresses crop, horticulture, plantation, livestock or aquaculture production and uses or studies remote sensing, proximal sensing/IoT, robotics, machine/deep learning, or their adoption. Drone spraying and postharvest food-authentication chemometrics are excluded.

**Sources** (queries in `search-strategy/`):

| Source | Date | Notes |
|---|---|---|
| Web of Science and Scopus exports, hand-search | to May 2026 | Scopus re-run pending |
| OpenAlex | Nov 2026 | Two searches: ASEAN-affiliated authors, and 2019–2026 articles and reviews with an ASEAN location in the title |
| Web of Science Core Collection | 22 Nov 2026 | 3,386 records |
| CAB Abstracts | 22 Nov 2026 | 2,431 records |
| IEEE Xplore | 22 Nov 2026 | 785 records, run as four split searches |
| Google Scholar Labs | Nov 2026 | Nine research questions, 217 results |
| Citation chasing | Nov 2026 | Forward citations of included studies |
| Downloaded papers | Nov 2026 | 11 relevant papers found among PDFs downloaded for reading |

Each included study records where it was found in `Found via`.

**Screening and audit**

- All records were screened by title and abstract.
- 23 Nov 2026: every included record was checked against OpenAlex/Crossref (DOI or exact title) and the WoS/CAB exports; 100 records were removed and 66 DOIs added or corrected.
- 29 Nov 2026: a scope review moved 9 food-authentication studies to the excluded file and kept 23 land-use/environment and adoption studies, tagged in `Scope check`.
- Later checks removed 6 abstract-only entries whose citations could not be traced and 1 study whose sites are in India.
- Excluded records are in their own file with a standardised `Exclusion category`.

**Verification**

- All 1,015 records are verified by a registered DOI, a Web of Science or CAB Abstracts record, or (for a few conference papers and regional journals not yet indexed) the full text itself.
- Journals were not checked for predatory status.

## How papers were classified

Workflow, in order:

1. **Search.** Queries run in Web of Science, CAB Abstracts, IEEE Xplore, OpenAlex and Google Scholar Labs (see `search-strategy/`).
2. **Screen.** Records were screened by title and abstract against the inclusion criteria.
3. **Classify from the abstract.** The code in [`classification/`](classification/) assigns the classification columns from title and abstract:
   - keyword rules (`tagger.py`) set task, platform, method, study type, scale, crop and the evidence columns;
   - pattern extraction (`extract.py`) pulls models, sensors, hardware, locations, metrics and data size.
4. **Download and read.** Full texts were downloaded, and language-model helpers read each PDF (instructions in `classification/prompts/`) to fill the `(full text)` columns. Domain labels were assigned from title and abstract by the same kind of helper. 25 papers could not be obtained and keep abstract-only records.
5. **Check.** Rule outputs were corrected by hand; `Main task` was about 87% correct on a 45-record test.

PDFs are not shared because of publisher copyright.

## Files

| File | Use |
|---|---|
| `database/SEA_AI_database_enhanced.xlsx` | **Start here.** Browsable workbook: Summary (live counts), Included, Candidates, Excluded, search logs |
| `database/SEA_AI_database.csv` | Included studies, UTF-8 **master copy** |
| `database/SEA_AI_database.ris` / `.bib` | Reference-manager import (BibTeX key = `Citation key`) |
| `database/SEA_AI_candidates.csv` | Studies still to verify |
| `database/SEA_AI_excluded_records.csv` | Excluded records with category and reason |
| `database/search_logs/` | Full result lists from IEEE, Web of Science, CAB Abstracts and Scholar Labs with screening decisions |
| `database/datapackage.json` | Frictionless schema for every file and column |
| `figures/` | Figures used in this README |
| `search-strategy/` | Search strings, screening criteria, WoS/Scopus queries |
| `classification/` | Keyword rules, extraction code and helper instructions used to classify the papers |
| `tools/` | Script that regenerates the data package |

CSV files are the master; regenerate the other formats from them. Validate with `frictionless validate database/datapackage.json`.

## Columns of the included table

Columns run in this order. Multi-value fields use `; `. Classification columns are never blank (`Not stated` where the abstract is silent). In the free-text columns an empty cell means missing: for `Full text` papers the paper does not report it, and for `Abstract only` papers the paper was not read (filter on `Detail source` to separate the two).

| Group | Columns |
|---|---|
| **Identity** | `Record ID` (stable; gaps are removed records), `Citation key`, `Year` |
| **Reference** | `Citation (APA 7)`, `Title`, `Authors`, `Journal / source`, `Volume`, `Issue`, `Pages`, `Publication type`, `DOI / link`, `WoS accession` |
| **Quality control** | `Citation status`, `Scope check` (`In scope`, or `In scope - … (reviewed)` for borderline studies kept after review), `Found via` |
| **Study context** | `Country`, `Sub-national location`, `Crop / commodity`, `Study type`, `Main task` (15 tasks) |
| **Technology** (from title/abstract) | `Primary domain`, `All domains`, `Platform / sensor`, `Sensors / data sources`, `Method`, `Uses AI/ML`, `AI models / algorithms`, `Hardware / software platform`, `Deployment form` |
| **Design and evidence** (from abstract) | `Scale`, `Evidence base`, `Multi-season data`, `Multi-site data`, `Farm context`, `Cost aspect`, `Open data / code`, `Data size`, `Reported performance` |
| **Abstract text** | `Study aim (from abstract)`, `Key result (from abstract)` (sentences extracted, not rewritten) |
| **Full-text extraction** | `Detail source` (`Full text` or `Abstract only`), then `Study site`, `Data / sensor detail`, `Data size`, `AI method detail`, `Validation design`, `Main results`, `Baseline compared`, `Deployment`, `Cost information`, `Limitations stated`, `Code / data link`, `Farmer involvement`, `Extraction note` (each with the suffix `(full text)`) |
| **Provenance** | `Notes`, `Abstract` |

The excluded file holds `Record ID`, `Year`, `Title`, `Country (as recorded)`, `Exclusion category`, `Exclusion reason`, `DOI`, `Cited in manuscript` and `Source`. Full column descriptions are in `datapackage.json`.

## Limitations

- **Keyword classification.** Country, crop, study type, main task, platform, method, `Uses AI/ML`, scale and the evidence columns come from keyword rules on the title and abstract with manual checks. `Main task` was about 87% correct on a 45-record test. Treat counts as approximate.
- **"Not stated" means the abstract did not say**, not that the paper lacks it. `Evidence base`, `Multi-site data`, `Farm context`, `Cost aspect` and `Open data / code` are the least complete.
- **Full-text columns** were extracted by a language model from 990 papers (some scanned PDFs were read by OCR). The 25 abstract-only records have these columns blank. Check any figure before quoting it; `Extraction note` records problems found. `Uses AI/ML` was set to No where the full text showed no machine learning.
- **"Verified"** means the DOI is registered and title, year and journal match Crossref/OpenAlex. Publisher pages were not opened and journals were not checked for predatory status.
- `Primary domain` and `All domains` were assigned by a language-model helper from the title and abstract (7 labels; `Primary domain` takes the first label by a fixed priority). They overlap with `Main task`; use `Main task` for application analyses.
- Some excluded records are still cited in the manuscript as context (`Cited in manuscript` = Yes).

## Team

- **Worasit Sangjan** (corresponding author), database design, screening, classification and analysis
- **Sirapoom Peanusaha** database design and screening
- **Kittiphum Pawikhum**
- **Ittipon Khuimphukhieo**

## Cite and license

Please cite the associated paper (citation to be added on publication). Data and search strategy are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Contact: Worasit Sangjan, [worasitsangjan.ws@gmail.com](mailto:worasitsangjan.ws@gmail.com)
