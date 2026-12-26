# Database guide

The CSV files are the master copies.

## Files

| File | Content |
|---|---|
| `SEA_AI_database.csv` | Included studies |
| `SEA_AI_database_enhanced.xlsx` | The same studies in Excel, with a summary, other records and search logs |
| `SEA_AI_database.ris`, `.bib` | References for Zotero, EndNote, Mendeley or LaTeX |
| `SEA_AI_excluded_records.csv` | 569 excluded records, with reasons |
| `SEA_AI_review_needed.csv` | 142 records that did not pass the journal check |
| `SEA_AI_reviews.csv` | 59 review papers |
| `SEA_AI_resources.csv` | 38 dataset, hardware, software or method papers |
| `SEA_AI_candidates.csv` | 944 records with no ASEAN site found in the title or abstract |
| `search_logs/` | Search results with screening decisions, one file per search |
| `datapackage.json` | Description of every file and column (Frictionless format) |

Only the included studies are counted in the review.

## Columns of the included studies

| Group | Columns |
|---|---|
| **Identity** | `Record ID`, `Citation key`, `Year` |
| **Reference** | `Citation (APA 7)`, `Title`, `Authors`, `Journal / source`, `Volume`, `Issue`, `Pages`, `Publication type`, `DOI / link`, `WoS accession` |
| **Checks** | `Citation status`, `Scope check`, `Found via` |
| **Study** | `Country`, `Sub-national location`, `Crop / commodity`, `Study type`, `Main task`, `Stage` |
| **Technology** | `Primary domain`, `All domains`, `Platform / sensor`, `Sensors / data sources`, `Method`, `Uses AI/ML`, `AI models / algorithms`, `Hardware / software platform`, `Deployment form` |
| **Evidence, from the abstract** | `Scale`, `Evidence base`, `Multi-season data`, `Multi-site data`, `Farm context`, `Cost aspect`, `Open data / code`, `Data size`, `Reported performance`, `Study aim`, `Key result` |
| **Details, from the full text** | `Detail source`, `Study site`, `Data / sensor detail`, `Data size`, `AI method detail`, `Validation design`, `Main results`, `Baseline compared`, `Deployment`, `Cost information`, `Limitations stated`, `Code / data link`, `Farmer involvement`, `Extraction note` |
| **Other** | `Notes` |

## Reading the values

- Several values in one cell are separated by `; `.
- `Not stated` means the abstract does not say.
- An empty cell means the information was not found, or the full text was not read. `Detail source` shows which.
- `Study aim` and `Key result` are single sentences taken from the abstract.
- `Main task` is the best column for comparing applications. The domain columns overlap with it.
- Gaps in `Record ID` are records that were removed.
