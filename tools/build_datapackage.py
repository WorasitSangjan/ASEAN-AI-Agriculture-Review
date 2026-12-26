"""Write database/datapackage.json (Frictionless Data Package) describing every CSV.
Usage: python tools/build_datapackage.py   (re-run if columns change)"""
import csv, json
from pathlib import Path
DB = Path(__file__).resolve().parent.parent / "database"
D = {  # column descriptions (Included table)
 "Record ID":"Stable identifier (AAI-#### included, CAN-#### candidates, EXC-#### excluded)",
 "Year":"Publication year (issue year)","Citation (APA 7)":"Formal reference, APA 7th edition",
 "Title":"Published title","Authors":"Full author list separated by '; '",
 "Journal / source":"Journal, proceedings or book title","Volume":"Volume","Issue":"Issue","Pages":"Page range or article number",
 "Publication type":"article, review, conference-paper, data-paper, book-chapter, ...",
 "DOI / link":"DOI URL, or CAB Abstracts / Web of Science record URL where no DOI exists",
 "Citation status":"How the record was verified (Verified - ...)",
 "Scope check":"'In scope', 'In scope - ... (reviewed)' for borderline studies kept after review",
 "Country":"ASEAN country/countries of study ('; '-separated) or 'Southeast Asia (regional)'",
 "Crop / commodity":"Crop or commodity studied (keyword-based, hand-checked)","Primary domain":"Single main technology domain",
 "All domains":"All technology domains that apply ('; '-separated)","Uses AI/ML":"Yes if the study applies machine learning or deep learning, including clustering",
 
 "Sub-national location":"Province, region or island named in title/abstract ('; '-separated); blank if none named",
 "Study aim (from abstract)":"Sentence from the abstract stating what the study set out to do (extracted, not rewritten)",
 "Key result (from abstract)":"Sentence from the abstract reporting the main result (extracted, not rewritten); blank if none found",
 "Sensors / data sources":"Satellites, UAV sensors, spectrometers, IoT sensors, surveys etc. named in title/abstract ('; '-separated)",
 "AI models / algorithms":"Specific AI/ML models or algorithms named in title/abstract ('; '-separated); 'not named in abstract' fallback when the abstract says only machine/deep learning",
 "Hardware / software platform":"Computing hardware or software platform named in title/abstract (Raspberry Pi, Arduino, Android app, web dashboard, ...)",
 "Deployment form":"Form in which the work was delivered, from abstract wording (mobile app, web app, edge/embedded, prototype, field-tested, lab/benchmark, review, dataset)",
 "Reported performance":"Up to four performance figures quoted in the abstract (accuracy, F1, R2, RMSE, ...)",
 "Data size":"Sample or data size quoted in the abstract (images, plots, farms, respondents, years, ...)",
 "Detail source":"Full text = the (full text) columns were read from the full text; Abstract only = those columns are blank",
 "Study site (full text)":"Study location and data years, from the full text","Data / sensor detail (full text)":"Exact sensors, satellites, UAV model, resolution, hardware, from the full text",
 "Data size (full text)":"Samples, images, plots, farms or years, from the full text","AI method detail (full text)":"Exact models, versions, key settings, software; 'Not AI: ...' when no machine learning was used",
 "Validation design (full text)":"Train/test split, cross-validation, independent field test, ground-truth source","Main results (full text)":"Headline results with numbers",
 "Baseline compared (full text)":"What the method was compared against","Deployment (full text)":"Prototype, app, field-tested or operational, if stated","Cost information (full text)":"Cost or low-cost claims with numbers, if stated",
 "Limitations stated (full text)":"Limitations the authors state","Code / data link (full text)":"Code or data repository link, if given","Farmer involvement (full text)":"Farmer survey, co-design or none, if stated",
 "Extraction note (full text)":"Problems the reader found: text cut off, abstract and table disagree, unit errors",
 "Study type":"Kind of study (technical development, applied analysis, review, adoption study, dataset)",
 "Main task":"Main agricultural task addressed (one value)",
 "Stage":"On-farm (measured on the living plant or animal, in the field, on planting material, or used to decide when to harvest) or Post-harvest (measured on harvested produce)",
 "Platform / sensor":"Data platform(s) or sensor(s) named in title/abstract ('; '-separated); 'Not stated' if none found",
 "Method":"Analytical method(s) named in title/abstract ('; '-separated); 'Uses AI/ML' is Yes when this lists machine or deep learning",
 "Scale":"Spatial scale of the study as stated in title/abstract","Evidence base":"Type of data evidence stated in the abstract",
 "Multi-season data":"Yes if the abstract states more than one season or year of data; otherwise 'Not stated'",
 "Multi-site data":"Yes if the abstract states more than one site, region or country; otherwise 'Not stated'",
 "Farm context":"Smallholder, large-scale or research setting if stated in title/abstract",
 "Cost aspect":"Low-cost/open-source emphasis or economic analysis, if stated in title/abstract",
 "Open data / code":"Yes if the abstract states data or code are released; otherwise 'Not stated'",
 
 "Found via":"Source where the study was found (Web of Science / Scopus / hand-search, Web of Science, OpenAlex, CAB Abstracts, IEEE Xplore, Google Scholar Labs, Citation chasing, Hand-search of downloaded papers)","WoS accession":"Web of Science UT number",
 "Citation key":"BibTeX key, matches SEA_AI_database.bib","Notes":"Location confirmation, title/year corrections",
 "Exclusion category":"Standardised reason group (Citation could not be verified, Not agriculture, Not ASEAN, Off-scope at title screening, No digital / AI component, Duplicate, Food authentication / lab chemometrics, Drone spraying, Published before 2019)","Exclusion reason":"Detailed reason the record was excluded","Country (as recorded)":"Country as recorded at screening",
 "Found via":"Search source","Check needed":"What must be confirmed before inclusion","Decision":"Screening decision",
}
ENUM = {"Uses AI/ML":["Yes","No"],"Multi-season data":["Yes","Not stated"],"Multi-site data":["Yes","Not stated"],"Open data / code":["Yes","Not stated"],
        "Study type":["Technical development (method, system or prototype)","Applied analysis / case study","Review / synthesis","Adoption, policy & socio-economic study","Dataset / data paper"],
        "Scale":["Field / farm / lab","Local (district / province / basin)","National","Regional / multi-country","Not stated"],
        "Primary domain":["Remote sensing","ML / DL","IoT / proximal sensing","Robotics / automation","Phenotyping","Adoption / enabling conditions","Other digital agriculture"]}
RES = [("included","SEA_AI_database.csv","Included studies (ASEAN, agriculture, digital/AI technology, 2019-2026)","Record ID"),
       ("candidates","SEA_AI_candidates.csv","Studies found but not yet verified","Record ID"),
       ("excluded","SEA_AI_excluded_records.csv","Screened records outside scope, with reasons","Record ID"),
       ("review-needed","SEA_AI_review_needed.csv","Records that did not pass the journal check; not counted","Record ID"),
       ("resources","SEA_AI_resources.csv","Short descriptor papers (dataset, hardware, software, method notes), kept as resources and not counted as studies","Record ID"),
       ("reviews","SEA_AI_reviews.csv","Review papers, kept for background and not counted as studies","Record ID"),
       ("log-scholar-labs","search_logs/SEA_AI_scholar_labs_results.csv","Google Scholar Labs search log",None),
       ("log-cab-abstracts","search_logs/SEA_AI_cab_abstracts_results.csv","CAB Abstracts search log (Nov 2026)",None),
       ("log-wos","search_logs/SEA_AI_wos_results.csv","Web of Science Core Collection search log (Nov 2026)",None),
       ("log-ieee","search_logs/SEA_AI_ieee_results.csv","IEEE Xplore search log (Nov 2026)",None),
       ("log-wos-author","search_logs/SEA_AI_wos_author_results.csv","Decisions for the Web of Science author-country search (Dec 2026)",None),
       ("log-wos-postharvest","search_logs/SEA_AI_wos_postharvest_results.csv","Decisions for the Web of Science post-harvest search (Dec 2026)",None),
       ("log-wos-author-rescreen","search_logs/SEA_AI_wos_author_rescreen_results.csv","Decisions for records first skipped in the Web of Science author-country search (Dec 2026)",None)]
res=[]
for name,f,desc,pk in RES:
    head=next(csv.reader(open(DB/f,encoding="utf-8-sig")))
    fields=[]
    for h in head:
        fd={"name":h,"type":"integer" if h=="Year" else "string"}
        if h in D: fd["description"]=D[h]
        if name=="included" and h in ENUM: fd["constraints"]={"enum":ENUM[h]}
        if h==pk: fd["constraints"]={**fd.get("constraints",{}),"required":True,"unique":True}
        fields.append(fd)
    sch={"fields":fields}
    if pk: sch["primaryKey"]=pk
    res.append({"name":name,"path":f,"profile":"tabular-data-resource","title":desc,"format":"csv","mediatype":"text/csv","encoding":"utf-8","schema":sch})
pkg={"name":"asean-ai-agriculture-literature","title":"ASEAN AI-in-Agriculture Literature Database",
 "description":"Studies on artificial intelligence and enabling digital technologies (remote sensing, proximal/IoT sensing, robotics, ML/DL) in agriculture across ASEAN, 2019-2026, with search logs and screening decisions. Supports the review 'Artificial Intelligence Applications and Opportunities Across the Diverse Agricultural Systems of ASEAN'.",
 "version":"2026-12-25","homepage":"https://github.com/WorasitSangjan/ASEAN-AI-Agriculture-Review","licenses":[{"name":"CC-BY-4.0","path":"https://creativecommons.org/licenses/by/4.0/","title":"Creative Commons Attribution 4.0"}],
 "contributors":[{"title":"Worasit Sangjan","role":"author"},{"title":"Sirapoom Peanusaha","role":"contributor"},{"title":"Kittiphum Pawikhum","role":"contributor"},{"title":"Ittipon Khuimphukhieo","role":"contributor"}],
 "keywords":["digital agriculture","precision agriculture","Southeast Asia","ASEAN","remote sensing","proximal sensing","Internet of Things","agricultural robotics","machine learning"],
 "resources":res}
json.dump(pkg,open(DB/"datapackage.json","w"),indent=2,ensure_ascii=False); print("Wrote",DB/"datapackage.json")
