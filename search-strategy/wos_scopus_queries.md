# Web of Science and Scopus queries

All queries cover 2019–2026 and papers in English.

## Web of Science

### Query 1: ASEAN place name

Run on 22 November 2026. 3,386 records.

```
TS=(("artificial intelligence" OR "machine learning" OR "deep learning" OR "neural network*" OR "computer vision" OR "random forest" OR "support vector" OR CNN OR YOLO* OR "remote sensing" OR satellite OR Sentinel* OR Landsat OR UAV* OR drone* OR "unmanned aerial" OR hyperspectral OR multispectral OR LiDAR OR "Internet of Things" OR IoT OR "wireless sensor*" OR "smart farm*" OR "precision agricultur*" OR "proximal sens*" OR robot* OR "unmanned ground vehicle*" OR "autonomous vehicle*" OR phenotyp*)
AND (agricultur* OR crop* OR farm* OR rice OR paddy OR "oil palm" OR sugarcane OR cassava OR maize OR rubber OR durian OR coffee OR cocoa OR banana OR fruit* OR orchard* OR plantation* OR livestock OR poultry OR aquacultur* OR shrimp OR greenhouse* OR hydroponic* OR horticultur*)
AND (Indonesia* OR Vietnam* OR "Viet Nam" OR Thailand OR Malaysia* OR Philippine* OR Myanmar OR Cambodia* OR Laos OR "Lao PDR" OR Singapore OR Brunei OR "Timor-Leste" OR "Southeast Asia*" OR "South-East Asia*" OR ASEAN OR Mekong))
AND PY=(2019-2026) AND DT=(Article OR Review) AND LA=(English)
```

### Query 2: author based in an ASEAN country

Run in December 2026. 8,471 records. `#1` is the search-history number of Query 1.

```
TS=(<same technology block as Query 1>) AND TS=(<same agriculture block as Query 1>)
AND CU=(Indonesia OR Vietnam OR Thailand OR Malaysia OR Philippines OR Myanmar OR Cambodia OR Laos OR Singapore OR Brunei OR "Timor-Leste")
AND PY=(2019-2026) AND DT=(Article OR Review) AND LA=(English)
NOT #1
```

### Query 3: post-harvest

Run on 23 December 2026. 2,707 records.

```
TS=((postharvest OR "post-harvest" OR grading OR "fruit sorting" OR "quality sorting" OR ripeness OR maturity OR "shelf life" OR freshness OR "quality assessment" OR "quality evaluation" OR "quality classification" OR "quality prediction" OR "quality monitoring" OR "non-destructive" OR nondestructive OR "defect detection" OR "storage quality" OR "cold chain" OR drying OR dryer)
AND ("machine learning" OR "deep learning" OR "neural network*" OR "artificial intelligence" OR "computer vision" OR "machine vision" OR "image processing" OR "image analysis" OR imaging OR hyperspectral OR multispectral OR "near infrared" OR NIR OR spectroscop* OR "electronic nose" OR "e-nose" OR "electronic tongue" OR sensor* OR "Internet of Things" OR IoT OR robot* OR acoustic)
AND (fruit* OR vegetable* OR mango* OR durian OR longan OR rambutan OR pineapple* OR banana* OR papaya OR citrus OR pomelo OR "dragon fruit" OR guava OR jackfruit OR avocado OR tomato* OR chili OR chilli OR onion* OR shallot* OR potato* OR mushroom* OR rice OR paddy OR grain* OR maize OR corn OR cassava OR bean* OR coffee OR cocoa OR cacao OR "oil palm" OR "palm fruit" OR coconut OR rubber OR latex OR sugarcane OR tea OR pepper OR seed* OR egg* OR meat OR chicken OR beef OR pork OR fish OR shrimp OR prawn OR milk OR "bird* nest*" OR "agricultural product*" OR "agricultural produce"))
AND (CU=(Indonesia OR Vietnam OR Thailand OR Malaysia OR Philippines OR Myanmar OR Cambodia OR Laos OR Singapore OR Brunei OR "Timor-Leste")
  OR TS=(Indonesia* OR Vietnam* OR "Viet Nam" OR Thailand OR Malaysia* OR Philippine* OR Myanmar OR Cambodia* OR Laos OR "Lao PDR" OR Singapore OR Brunei OR "Timor-Leste" OR "Southeast Asia*" OR ASEAN OR Mekong))
AND PY=(2019-2026) AND DT=(Article) AND LA=(English)
```

## Scopus

Not run. Given for reuse.

### Query 1: ASEAN place name

```
TITLE-ABS-KEY ( ( "artificial intelligence" OR "machine learning" OR "deep learning" OR "neural network*" OR "computer vision" OR "random forest" OR "support vector" OR cnn OR yolo* OR "remote sensing" OR satellite OR sentinel* OR landsat OR uav* OR drone* OR "unmanned aerial" OR hyperspectral OR multispectral OR lidar OR "internet of things" OR iot OR "wireless sensor*" OR "smart farm*" OR "precision agricultur*" OR "proximal sens*" OR robot* OR "unmanned ground vehicle*" OR "autonomous vehicle*" OR phenotyp* )
AND ( agricultur* OR crop* OR farm* OR rice OR paddy OR "oil palm" OR sugarcane OR cassava OR maize OR rubber OR durian OR coffee OR cocoa OR banana OR fruit* OR orchard* OR plantation* OR livestock OR poultry OR aquacultur* OR shrimp OR greenhouse* OR hydroponic* OR horticultur* )
AND ( indonesia* OR vietnam* OR "viet nam" OR thailand OR malaysia* OR philippine* OR myanmar OR cambodia* OR laos OR "lao pdr" OR singapore OR brunei OR "timor-leste" OR "southeast asia*" OR "south-east asia*" OR asean OR mekong ) )
AND PUBYEAR > 2018 AND PUBYEAR < 2027
AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "re" ) )
AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

### Query 2: author based in an ASEAN country

Use the first two blocks of Query 1 and replace the place block with:

```
AND AFFILCOUNTRY ( indonesia OR vietnam OR thailand OR malaysia OR philippines OR myanmar OR cambodia OR laos OR singapore OR brunei OR "timor-leste" )
```
