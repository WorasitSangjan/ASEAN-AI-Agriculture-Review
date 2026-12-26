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

`common.py` holds the word lists. `prompts/` holds the instructions given to the language models.

## Who did what

| Task | Code | Language model (Claude) | Person |
|---|---|---|---|
| Search | OpenAlex | Helped run the searches | Signed in to and searched the other databases, on their websites |
| Remove duplicates | Yes | | |
| Screen: place-name searches | First filter | Reviewed the titles that passed | Set the rules |
| Screen: author-country search | | All titles and abstracts | Set the rules |
| Screen: post-harvest search | First filter | The 848 records left | Set the rules |
| Download papers | | | Yes |
| Read full texts | Prepared the text | Yes | Checked questions as they came up |
| Label | First labels | Second and third coding | 100-paper check planned |
| Count and draw figures | Yes | | |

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

- **Exactly:** the agreement between codings (08) and the counts for Figures 2, 3, 5, 7c and S1 (10).
- **Closely:** the keyword screening (03). It gives the same result as our Web of Science log for 95% of new records.
- **Not exactly:** the search, because databases change, and the decisions made by reading.

These are cleaned versions of the working scripts, with the same rules. `01_search_openalex.py` was rewritten for this repository and has not been run against the live service. Single corrections made after reading are in the database and the search logs, not in the code.
