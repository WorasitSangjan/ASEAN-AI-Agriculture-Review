# Classification code

How the columns of `database/SEA_AI_database.csv` were assigned. Run order was keyword rules first, then language-model helpers, then manual checks.

- `tagger.py`: keyword rules applied to the title and abstract for `Main task`, `Platform / sensor`, `Method`, `Study type`, `Scale`, `Crop / commodity`, `Evidence base`, `Multi-season data`, `Multi-site data`, `Farm context`, `Cost aspect`, `Open data / code` and `Uses AI/ML`. The first matching rule wins; the order of rules is the priority.
- `extract.py`: pattern-based extraction of `AI models / algorithms`, `Sensors / data sources`, `Hardware / software platform`, sub-national locations, reported metrics, `Data size`, `Deployment form`, and the aim and result sentences.
- `prompts/fulltext_extraction.md` and `prompts/fulltext_extra_fields.md`: instructions given to language-model helpers that read each full-text PDF and filled the 13 `(full text)` columns.
- `prompts/domain_labels.md`: instructions for assigning `All domains`. `Primary domain` is then taken from the labels by a fixed priority (Robotics / automation, IoT / proximal sensing, Phenotyping, Remote sensing, ML / DL, Adoption / enabling conditions, Other).

Requires Python 3.9+ and pandas. Rules are keyword-based, so results are approximate (see Limitations in the main README). Full-text PDFs are not included because of publisher copyright.
