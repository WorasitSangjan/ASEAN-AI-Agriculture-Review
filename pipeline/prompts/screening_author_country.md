# Screening titles and abstracts: author-country search (Query 2)

Decide per paper using only its title, keywords and abstract.

**Include** if all are true:

- (a) the topic is crop, horticulture, plantation, forestry plantation, aquaculture or fisheries, livestock production, or agricultural soil, water or environment for farming;
- (b) it develops or applies AI, machine learning or deep learning, remote or proximal sensing (satellite, UAV, hyperspectral, imaging, spectroscopy), IoT or sensor systems, robotics or automation, or data-driven modelling;
- (c) it is not clearly based outside ASEAN.

**Exclude** if:

- it is off-topic (food safety microbiology, biomedical, human health, chemistry, energy, food processing only, urban or non-farm, pure genetics without technology);
- it has no technology component;
- the data or site is clearly outside ASEAN (another named country, a public foreign dataset with no ASEAN data, or a global or generic review).

For included papers also give: `site` (ASEAN country code, or REG for several; if no place is named, the first ASEAN country in the author addresses), `named` (true if an ASEAN country, place or context is named) and `type` (research or review).

Write one JSON line per paper: `{"id":..., "d":"inc|exc", "site":..., "named":..., "type":..., "r":"3-6 word reason"}`. Cover every row.
