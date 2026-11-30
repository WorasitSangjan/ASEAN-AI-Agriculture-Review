# Web of Science and Scopus Queries (November 2026)

**Scope:** AI and enabling technologies (remote sensing, proximal/in-field sensing and IoT, robotics/automation, ML/DL, phenotyping) in agriculture across ASEAN member states and Timor-Leste.
**Window:** 2019–2026 · **Document types:** Article, Review · **Language:** English

Run **Query 1** in each database. Query 1 finds studies that name an ASEAN location in the title, abstract, or keywords. **Query 2** is optional: it finds studies with ASEAN-affiliated authors that don't name a location. It produces more noise, but it catches studies whose site appears only in the full text.

---

## Web of Science Core Collection (Advanced Search)

### Query 1: topic + ASEAN location

```
TS=(("artificial intelligence" OR "machine learning" OR "deep learning" OR "neural network*" OR "computer vision" OR "random forest" OR "support vector" OR CNN OR YOLO* OR "remote sensing" OR satellite OR Sentinel* OR Landsat OR UAV* OR drone* OR "unmanned aerial" OR hyperspectral OR multispectral OR LiDAR OR "Internet of Things" OR IoT OR "wireless sensor*" OR "smart farm*" OR "precision agricultur*" OR "proximal sens*" OR robot* OR "unmanned ground vehicle*" OR "autonomous vehicle*" OR phenotyp*)
AND (agricultur* OR crop* OR farm* OR rice OR paddy OR "oil palm" OR sugarcane OR cassava OR maize OR rubber OR durian OR coffee OR cocoa OR banana OR fruit* OR orchard* OR plantation* OR livestock OR poultry OR aquacultur* OR shrimp OR greenhouse* OR hydroponic* OR horticultur*)
AND (Indonesia* OR Vietnam* OR "Viet Nam" OR Thailand OR Malaysia* OR Philippine* OR Myanmar OR Cambodia* OR Laos OR "Lao PDR" OR Singapore OR Brunei OR "Timor-Leste" OR "Southeast Asia*" OR "South-East Asia*" OR ASEAN OR Mekong))
AND PY=(2019-2026) AND DT=(Article OR Review) AND LA=(English)
```

### Query 2 (optional): ASEAN author affiliation, no location named

```
TS=(<same technology block as Query 1>) AND TS=(<same agriculture block as Query 1>)
AND CU=(Indonesia OR Vietnam OR Thailand OR Malaysia OR Philippines OR Myanmar OR Cambodia OR Laos OR Singapore OR Brunei OR "Timor-Leste")
AND PY=(2019-2026) AND DT=(Article OR Review) AND LA=(English)
NOT #1
```

(`#1` is the search-history number of Query 1.)

### Exporting

1. Choose **Export → Tab delimited file** (or **Excel**). Under **Record content**, select **Full Record**.
2. Web of Science exports at most 1,000 records at a time. Export in batches using **Records from… to…**, e.g. 1–1000, then 1001–2000.
3. Save the files as `WoS_Q1_part1.txt`, `WoS_Q1_part2.txt`, and so on (and `WoS_Q2_...` if you ran Query 2).

---

## Scopus (Advanced document search)

### Query 1: topic + ASEAN location

```
TITLE-ABS-KEY ( ( "artificial intelligence" OR "machine learning" OR "deep learning" OR "neural network*" OR "computer vision" OR "random forest" OR "support vector" OR cnn OR yolo* OR "remote sensing" OR satellite OR sentinel* OR landsat OR uav* OR drone* OR "unmanned aerial" OR hyperspectral OR multispectral OR lidar OR "internet of things" OR iot OR "wireless sensor*" OR "smart farm*" OR "precision agricultur*" OR "proximal sens*" OR robot* OR "unmanned ground vehicle*" OR "autonomous vehicle*" OR phenotyp* )
AND ( agricultur* OR crop* OR farm* OR rice OR paddy OR "oil palm" OR sugarcane OR cassava OR maize OR rubber OR durian OR coffee OR cocoa OR banana OR fruit* OR orchard* OR plantation* OR livestock OR poultry OR aquacultur* OR shrimp OR greenhouse* OR hydroponic* OR horticultur* )
AND ( indonesia* OR vietnam* OR "viet nam" OR thailand OR malaysia* OR philippine* OR myanmar OR cambodia* OR laos OR "lao pdr" OR singapore OR brunei OR "timor-leste" OR "southeast asia*" OR "south-east asia*" OR asean OR mekong ) )
AND PUBYEAR > 2018 AND PUBYEAR < 2027
AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "re" ) )
AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

### Query 2 (optional): ASEAN author affiliation

Use the same technology and agriculture blocks as Query 1. Replace the location block with:

```
AND AFFILCOUNTRY ( indonesia OR vietnam OR thailand OR malaysia OR philippines OR myanmar OR cambodia OR laos OR singapore OR brunei OR "timor-leste" )
```

### Exporting

1. Select all results, then choose **Export → CSV**.
2. Tick **Citation information**, **Bibliographical information**, and **Abstract & keywords**.
3. If there are more than 2,000 results, split the export by year: add `AND PUBYEAR = 2024` to the query, and so on.
4. Save the files as `Scopus_Q1_2019-2022.csv`, `Scopus_Q1_2023.csv`, and so on.

---

## After export

Put all exported files in the `Paper_AI@Thai/exports_2026-11/` folder. They will then be:

1. merged and deduplicated by DOI and normalised title, against each other and against `SEA_AI_database.csv` and `SEA_AI_excluded_records.csv`;
2. screened against the criteria in `search_strategy.md` §4 (ASEAN site, agriculture, technology scope, no drone-spraying studies);
3. added to the included and excluded files with `Source = WoS 2026-11` or `Scopus 2026-11`;
4. counted for the PRISMA diagram (records identified per database → duplicates removed → screened → included).

Record the date each search was run and the number of hits, so that these figures can be reported in the Methods section.
