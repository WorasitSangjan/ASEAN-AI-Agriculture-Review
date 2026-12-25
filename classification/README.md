# Classification

How the studies were labelled. The rules are in the [rulebook](RULEBOOK.md).

| File | Content |
|---|---|
| `RULEBOOK.md` | Rules for including and labelling studies, and how well the codings agreed |
| `tagger.py` | Keyword rules that gave the first labels from the title and abstract |
| `extract.py` | Patterns that find models, sensors, locations, metrics and data size in the abstract |
| `prompts/` | Instructions for the language models that read the full texts and assigned domains |

The first labels came from the code and were then checked against the full texts. To run the code, you need Python 3.9 or later, pandas, and your own copy of the abstracts.
