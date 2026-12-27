# Pipeline

The code and instructions used to build the database, in order. The stages match Figure 1 of the review.

| Stage in Figure 1 | File | What it does |
|---|---|---|
| Found | `01_search_openalex.py` | Searches OpenAlex |
| Found | `02_remove_duplicates.py` | Joins the result files, removes duplicates and marks known records |
| Screened | `03_screen_records.py` | Screens titles and abstracts with keyword rules |
| Included | `04_prepare_full_text.py` | Turns PDFs into text and matches them to records |
| Included | `05_merge_reading_notes.py` | Adds the notes from the full-text reading |
| Included | `06_label_studies.py` | Gives the first labels (rules in `tagger.py` and `extract.py`) |
| Included | `07_set_aside_types.py` | Sets aside reviews and dataset, hardware or method papers |
| Included | `08_compare_codings.py` | Measures how well the two codings agree |
| Database | `09_export_references.py` | Writes the `.ris` and `.bib` files |
| Database | `10_count_for_figures.py` | Counts the studies for the figures |

## Code and researcher roles

| Task | Code | Researchers |
|---|---|---|
| Search | Queries OpenAlex | Searched the other databases through their websites |
| Prepare records | Merges results and removes duplicates | |
| Screen records | Applies keyword filters to the place-name and post-harvest searches | Set the screening rules |
| Read full texts | Converts PDFs to text, matches papers to records and merges reading notes | Downloaded papers and checked questions that arose during extraction |
| Check labels | Assigns initial labels and measures agreement between coding rounds | Plan to check a random sample of 100 papers |
| Produce figures | Counts studies and draws figures | |

`common.py` contains the keyword lists. The [review instructions](prompts/) cover the automated steps outside these scripts. These included reviewing the retained place-name titles, screening all author-country records and the 848 post-harvest records that passed the filter, extracting full-text notes and performing the second and third coding rounds.

## Try it

These three work with the public files:

```
pip install -r requirements.txt
python 08_compare_codings.py
python 09_export_references.py --out my_folder
python 10_count_for_figures.py --check
```

The other steps need your own exports, abstracts or PDFs, which we cannot share. Add `-h` to any script to see how to use it.

## What can be repeated

- **Exactly:** the agreement between codings (08) and the counts for Figures 2, 3, 4, 6c and S1 (10).
- **Closely:** the keyword screening (03). It gives the same result as our Web of Science log for 95% of new records.
- **Not exactly:** the search, because databases change, and the decisions made by reading.

These are cleaned versions of the working scripts, with the same rules. `01_search_openalex.py` was rewritten for this repository and has not been run against the live service. Single corrections made after reading are in the database and the search logs, not in the code.
