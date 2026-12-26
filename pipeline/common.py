"""Word lists and small helpers shared by the pipeline scripts."""
import re

import pandas as pd

ASEAN = {"ID": "Indonesia", "VN": "Vietnam", "TH": "Thailand", "MY": "Malaysia", "PH": "Philippines", "MM": "Myanmar",
         "KH": "Cambodia", "LA": "Laos", "SG": "Singapore", "BN": "Brunei", "TL": "Timor-Leste"}

# ASEAN places
PLACE = re.compile(
    r"indonesia|viet ?nam|mekong|thai|malaysia|sabah|sarawak|philippine|luzon|mindanao|visayas|myanmar|"
    r"burma|cambodia|\blao|singapore|brunei|timor|southeast asia|south-east asia|asean|java\b|sumatra|"
    r"kalimantan|borneo|bali\b|sulawesi|papua|selangor|johor|perak|kedah|kelantan|pahang|terengganu|"
    r"bogor|aceh|riau|lampung|irrawaddy|ayeyarwady|bangkok|chiang|isan\b|hanoi|red river|dak lak|"
    r"an giang|can tho|nueva ecija|iloilo|davao|yangon|phnom|battambang|vientiane"
)

# Places outside ASEAN
FOREIGN = re.compile(
    r"\bchina\b|\bindia\b|bangladesh|nepal|pakistan|sri lanka|africa|brazil|japan|korea|taiwan|"
    r"australia|europe|iran|turkey|egypt|nigeria|ethiopia|kenya|usa\b|united states|mexico|colombia|peru"
)

# Farming subjects, looked for in the title
FARMING = re.compile(
    r"agricult|crop|farming|\bfarm\b|farmer|rice|paddy|oil palm|palm oil|fresh fruit bunch|sugarcane|"
    r"cassava|maize|corn\b|rubber|durian|coffee|cocoa|cacao|banana|fruit|orchard|plantation|livestock|"
    r"poultry|chicken|cattle|aquacult|shrimp|fish|greenhouse|hydropon|horticult|vegetable|yield|irrigat|"
    r"pest|weed|\btea\b|coconut|mango|pineapple|chili|pepper|soil|plant disease|leaf|seed"
)

# Digital, sensing and AI methods, looked for in the title and abstract
TECHNOLOGY = re.compile(
    r"machine learning|deep learning|neural network|convolutional|\bcnn\b|yolo|random forest|"
    r"support vector|\bsvm\b|xgboost|gradient boost|lstm|transformer|artificial intelligence|\bai\b|"
    r"computer vision|image processing|image analysis|remote sens|satellite|sentinel|landsat|modis|"
    r"synthetic aperture|lidar|\buav|drone|unmanned aerial|hyperspectral|multispectral|"
    r"internet of things|\biot\b|wireless sensor|sensor network|sensor|robot|autonomous|automat|"
    r"google earth engine|near.infrared|smart (farm|agri|irrigation|greenhouse)|precision agri|"
    r"detection|classification|monitoring system"
)

# Topics outside the review, looked for in the title
OFF_TOPIC = re.compile(
    r"forest|mangrove|peat|deforest|flood|landslide|urban|coral|seagrass|malaria|dengue|covid|tourism|"
    r"carbon stock|biodiversity|wildlife|\bbird|primate|elephant|tiger|\bprice|mosquito|water quality|"
    r"river discharge|groundwater|erosion|land use|land cover|lulc|wetland|rainfall|precipitation|"
    r"drought index|virus|genom|\bpcr\b|antibiot|microplastic|air pollution|emission|haze|fire\b|"
    r"wildfire|burn|salinity intrusion|estuar|coastline|shoreline|sea level|typhoon|cyclone|earthquake|"
    r"hydropower|reservoir|lake\b|soil erosion|sediment|heavy metal|pesticide residue|food safety|"
    r"nutrition|diet|health|disease outbreak|epidemi|insurance|credit|market|supply chain|blockchain|"
    r"e-commerce|consumer"
)

# The same for IEEE Xplore, where many titles are about energy and networks
OFF_TOPIC_IEEE = re.compile(
    r"wind|solar|photovoltaic|power system|power grid|\bgrid\b|energy|battery|electric|5g|6g|antenna|"
    r"wireless power|microgrid|load forecast|smart city|traffic|vehicle routing|forest|mangrove|peat|"
    r"flood|landslide|urban|coral|covid|tourism|biodiversity|wildlife|\bprice|water quality|land use|"
    r"land cover|rainfall|precipitation|genom|health|epidemi|market|supply chain|blockchain|e-commerce|"
    r"consumer|education|fire\b|earthquake|typhoon"
)


def norm(text):
    """Lower-case letters and digits only, used to compare titles."""
    return re.sub(r"[^a-z0-9]", "", str(text).lower())


def clean_doi(text):
    """10.1234/abc from any way of writing a DOI."""
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", str(text).strip().lower())


def read_table(path):
    """Read a CSV, Excel or Web of Science tab-delimited file as text."""
    path = str(path)
    if path.endswith((".xlsx", ".xls")):
        df = pd.read_excel(path, dtype=str)
    elif path.endswith((".txt", ".tsv")):
        df = pd.read_csv(path, sep="\t", dtype=str, quoting=3, encoding="utf-8-sig", index_col=False)
    else:
        df = pd.read_csv(path, dtype=str, encoding="utf-8-sig")
    return df.fillna("")


# Column names used by each source, changed to one set of names
COLUMNS = {"UT": "id", "WoS ID": "id", "Record ID": "id", "TI": "title", "Title": "title", "Article Title": "title", "Document Title": "title",
           "AB": "abstract", "Abstract": "abstract", "Abstract preview": "abstract", "DI": "doi", "DOI": "doi", "DOI / link": "doi",
           "PY": "year", "Year": "year", "Publication Year": "year", "SO": "journal", "Journal": "journal", "Journal / source": "journal",
           "Publication Title": "journal", "DT": "type", "Type": "type", "AF": "authors", "Authors": "authors", "DE": "keywords"}


def standard(df):
    df = df.rename(columns={c: COLUMNS[c] for c in df.columns if c in COLUMNS})
    for c in ("id", "title", "abstract", "doi", "year", "journal", "type", "authors", "keywords"):
        if c not in df:
            df[c] = ""
    return df
