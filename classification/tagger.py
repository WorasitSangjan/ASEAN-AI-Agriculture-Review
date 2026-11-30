import re, pandas as pd
def rx(p): return re.compile(p, re.I)
# ---------- task (first match on title, then on abstract) ----------
TASKS=[
 ('Livestock & aquaculture monitoring', rx(r'aquacultur|shrimp|\bfish|\bpond|livestock|cattle|poultry|\bpig\b|swine|dairy|broiler|\bmilk|chicken|goat|\bcow\b|turtle|crab|seaweed|\bbees?\b|stingless')),
 ('Robotics & mechanisation', rx(r'robot|autonomous|\btractor|mechani[sz]ation|harvester|automation|\bugv\b|manipulator|picking|\bgripper|unmanned ground|automated seeding|transplanter')),
 ('Weed detection & management', rx(r'\bweed')),
 ('Disease & pest detection', rx(r'disease|\bpests?\b|pest (detection|classification|management|occurrence)|blight|\brust\b|infest|stem rot|ganoderma|bagworm|planthopper|\bwilt|\bvirus|fungal|leaf spot|pathogen|aphid|\bmites?\b|nematode|\bbsr\b|leaf fall|mosaic disease|huanglongbing')),
 ('Produce quality, grading & authenticity', rx(r'ripeness|maturity|grading|\bsorting|sorter|adulterat|authentic|geographical origin|traceab|quality (classification|assessment|inspection|grading|prediction|estimation|determination)|post-?harvest|moisture content|shelf|rapid (detection|determination|identification|quantification)|dry matter|sugar content|oil content|egg|bean classification|seed classification|variety (classification|identification|recognition)|species (classification|identification)|defect|freshness|bruis')),
 ('Fruit, tree & plant detection / counting', rx(r'tree (detection|counting|crown|height)|palm (detection|counting|tree)|fruit (detection|counting|recognition)|counting|plant (counting|detection)|detect(ion|ing) (of )?(oil palm|trees|fruit|banana|coconut|durian|dragon)|crown|individual tree|object detection|banana plant|dragon fruit')),
 ('Yield & production forecasting', rx(r'\byield|(rice|crop|corn|maize|palm|sugarcane|paddy|coffee|rubber|cassava) production|production (forecast|prediction|estimation|model)|harvest (time|date|prediction)|productivity (prediction|estimation|model)|forecasting (of )?(rice|corn|crop|production)|crop production')),
 ('Soil properties & fertility', rx(r'\bsoil|salinity|salt-affected|fertili[sz]|nutrient|nitrogen|\bnpk\b|\bph\b|organic carbon|macronutrient|chlorophyll|\bspad\b|leaf (nutrient|phosphorus)')),
 ('Water, irrigation & drought', rx(r'irrigat|drought|evapotranspiration|water (management|level|stress|use|resource|quality|balance|storage|availability|productivity|footprint)|\bflood|rainfall|precipitation|inundat|hydrolog|\btank')),
 ('Crop & plantation mapping', rx(r'cropland|crop data|mapping|\bmaps?\b|extent|delineat|cropping (pattern|intensity|system|calendar|season)s?|crop (type|classification|calendar|identification|rotation)|land cover|land use|land-use|planting (date|window)|transplant|paddy (field|rice)|detection of (rice|oil palm|rubber|plantation)|plantation (area|detection|map)|phenolog|ratoon|harvested area|area estimation|rice (field|area)|growth (stage|phase)s?')),
 ('Crop growth, biomass & carbon', rx(r'growth|biomass|carbon|\blai\b|leaf area|vegetation index|\bndvi|canopy|phenotyp|plant height|trait|monitoring of (crop|paddy|rice)')),
 ('Climate & land suitability', rx(r'land degradation|degradation|erosion|suitability|climate (change|variab|impact|suitab)|\benso\b|el ni[nñ]o|agroclimat|climate-smart|projected|scenario')),
 ('Adoption, policy & socio-economic', rx(r'adoption|adopt\b|perception|willingness|readiness|acceptance|attitude|usability|farmers\W+(perspective|view|preference|income|prosperity)|policy|regulat|extension|barrier|digitali[sz]ation|digital (agriculture|technolog|extension|innovation)|income|welfare|investment|entrepreneur|training|stakeholder|socio|supply chain|value chain|business model|farmer registry')),
 ('Smart farm monitoring & control (IoT)', rx(r'controlled environment|vertical farm|indoor (farm|farming)|\biot\b|internet of things|smart (farm|agri|greenhouse|irrigation|water|hydroponic)|greenhouse|hydroponic|aquaponic|sensor (network|node|system)|wireless|lora|monitoring system|control system|automatic (control|irrigation|watering)|arduino|microcontroller|\bgsm\b|dashboard|web (application|based)|mobile app|application for|platform')),
]
WEAK=['Smart farm monitoring & control (IoT)','Adoption, policy & socio-economic','Climate & land suitability','Crop growth, biomass & carbon']
STRONG=['Livestock & aquaculture monitoring','Robotics & mechanisation','Weed detection & management','Disease & pest detection']
def _first(text):
    best=None
    for k,(name,p) in enumerate(TASKS):
        m=p.search(text)
        if m:
            key=(0 if name in STRONG else 1, (m.start()+(1000 if name in WEAK else 0)) if name not in STRONG else k, k)
            if best is None or key<best[0]: best=(key,name)
    return best[1] if best else None
ECON=rx(r'economic (advantage|analysis|viability|feasibility|benefit|impact|evaluation)|cost-?benefit|profitab|techno-?economic|income|investment|willingness to pay')
def _first_abs(abstract):
    a=abstract[:700]; best=None
    for k,(name,p) in enumerate(TASKS):
        if name in ('Adoption, policy & socio-economic','Robotics & mechanisation','Climate & land suitability'): continue
        n=len(p.findall(a))
        if n>=1 and (name not in STRONG or n>=2):
            if best is None or n>best[0]: best=(n,name)
    return best[1] if best else None
def task(title, abstract):
    if ECON.search(title): return 'Adoption, policy & socio-economic'
    r=_first(title)
    if r: return r
    return _first_abs(abstract) or 'Other / general'
# ---------- platform / sensor ----------
PLAT=[
 ('Satellite optical', rx(r'sentinel-?2|landsat|\bmodis\b|planetscope|\bspot-?[5-7]\b|worldview|pleiades|avnir|\bviirs\b|proba-?v|\bprisma\b|satellite (imagery|image|data|remote)|remote sensing (data|imagery|image)|optical (imagery|data|satellite)|earth observation|google earth engine|\bgee\b|himawari|aster\b|quickbird|ikonos|geoeye|cbers|gaofen|\bsatellite')),
 ('Satellite SAR / radar', rx(r'sentinel-?1|\bsar\b|synthetic aperture|palsar|radarsat|terrasar|cosmo-?skymed|backscatter|\bradar\b|alos-?2')),
 ('Satellite climate / soil-moisture / lidar products', rx(r'\bsmap\b|\bgrace\b|\bgpm\b|\bchirps\b|\bera5|cygnss|\bgedi\b|icesat|trmm|\bcmip|reanalysis|gldas|gimms|smos\b|amsr')),
 ('UAV / drone', rx(r'\buavs?\b|\buas\b|drone|unmanned aerial|aerial (image|vehicle|photo|survey|platform)|quadcopter|multirotor|octocopter|aerial multispectral')),
 ('Ground-based spectroscopy / hyperspectral', rx(r'near[- ]?infrared|\bnir\b|spectroscop|hyperspectral|spectrometer|vis-?nir|\bftir\b|\blibs\b|raman|spectral (reflectance|signature|data|analysis)|e-?nose|electronic nose|\bimaging spectro|fluorescence|x-?ray|ground penetrating|\bgpr\b|\bimu\b|terahertz|\bnmr\b|gc-?ms|ion mobility|impedance')),
 ('Camera / RGB imagery (field, handheld, smartphone)', rx(r'smartphone|mobile (phone|device|app)|\brgb\b|digital (image|camera)|camera|computer vision|machine vision|image (processing|classification|analysis|dataset|recognition|segmentation)|\bimages\b|photograph|\byolo|stereo|depth camera|webcam|raspberry pi camera|object detection|thermal (image|camera|imag)')),
 ('IoT / wireless sensor network', rx(r'\biot\b|internet of things|wireless sensor|\bwsn\b|lora|zigbee|sensor node|microcontroller|arduino|esp32|esp8266|raspberry|\bgsm\b|\bnb-?iot|sensors? (system|network|data|based)|soil (moisture|sensor)|monitoring system|data logger|embedded|\b5g\b|\bplc\b|telemetry|\bmqtt')),
 ('Robot / vehicle platform', rx(r'robot|autonomous (vehicle|tractor|mobile|fleet|platform)|unmanned ground|\bugv\b|tractor|harvester|\bagv\b|manipulator|mobile platform|walk-behind')),
 ('LiDAR / 3D laser scanning', rx(r'lidar|laser scanning|\btls\b|point cloud|structure-from-motion|photogrammetr|\bsfm\b|3d (reconstruction|model|scan)')),
 ('Weather / climate station data', rx(r'weather (data|station|record|information)|meteorolog|climate (data|record)|climatic (data|variable)|station data|rainfall (data|record)')),
 ('Survey / interview / records', rx(r'questionnaire|\bsurvey|interview|focus group|respondent|household|case study of farm|farm records|statistical data|census|secondary data|expert|delphi|stakeholder|workshop|\bsem\b|structural equation|\bpls-sem')),
 ('GIS / geospatial data', rx(r'\bgis\b|geospatial|geographic information|spatial (analysis|data|model|database|distribution|pattern)|\bdem\b|digital elevation|land use map|cadastr')),
]
def platform(t):
    out=[n for n,p in PLAT if p.search(t)]
    # collapse redundant
    return '; '.join(out) if out else 'Not stated'
# ---------- method ----------
M_DL=rx(r'deep learning|convolutional|\bcnns?\b|\byolo|u-?net|\bresnet|efficientnet|mobilenet|densenet|\bvgg|transformer|\blstm|\brnn\b|\bgru\b|autoencoder|deeplab|faster r-?cnn|mask r-?cnn|segment anything|deep neural|\bdnn\b|\bgan\b|attention (mechanism|network|module)|swin|detectron|\bvit\b|neural network|bi-?lstm|temporal convolution|graph neural|inception|alexnet|googlenet|transfer learning|few-shot|self-supervised|foundation model|large language model|\bllm|generative ai|\bsam\b|grounding dino|diffusion')
M_ML=rx(r'machine learning|random forest|\bsvm|support vector|xgboost|gradient boost|\bgbdt|\bgbm\b|decision tree|\bcart\b|k-?nn|k-nearest|naive bayes|logistic regression|\bann\b|artificial neural|\bmlp\b|multi-?layer perceptron|extreme learning|\belm\b|ensemble|k-?means|clustering|lightgbm|catboost|adaboost|\bpls-?r\b|partial least squares|\bpca\b|principal component|supervised classification|maximum likelihood|\bgaussian process|\bsvr\b|\bsom\b|self-organi[sz]ing|bayesian|lasso|ridge regression|elastic net|stacking|bagging|reinforcement learning|automl|data mining|neuro-fuzzy|\banfis\b|\barima\b.*(ann|neural)|\bprophet\b|artificial intelligence|\bai\b|\bml\b|object-based|\bobia\b|geobia|dynamic time warping')
M_STAT=rx(r'\bndvi|\bevi\b|\bsavi\b|\bndwi\b|vegetation index|vegetation indices|spectral index|threshold|regression|correlation|anova|kriging|geostatist|time[- ]series (analysis|decomposition)|\barima\b|trend analysis|mann-kendall|statistical|spatial analysis|index-based|\bndsi\b|\bndbi\b|\bndvi\b|exponential smoothing|descriptive|econometric|propensity|difference-in-differences|\bsem\b|\bpls-sem|factor analysis|multivariate|chemometric')
M_PROC=rx(r'\bapsim|aquacrop|oryza ?(2000|v\d|model|crop model)|simriw|\bdssat|crop (growth )?model|cropwat|\bswat\b|process-based|hydrological model|\bwofost|biophysical model|mechanistic|\bsebal|\bsebs\b|energy balance|radiative transfer|\bprosail')
M_RULE=rx(r'fuzzy|rule-?based|genetic algorithm|\bnsga|particle swarm|\bpso\b|optimi[sz]ation|\bahp\b|multi-criteria|\bmce\b|linear programming|simulation|phenology-based|decision support|expert system|if-then|heuristic|swarm|metaheuristic|path planning|stochastic')
def methods(title, abstract):
    t=title+' . '+abstract
    out=[]
    dl=bool(M_DL.search(t)); ml=bool(M_ML.search(t))
    # 'neural network' alone counts as ML (ANN) unless DL cue present
    dl_strict=rx(r'deep learning|convolutional|\bcnns?\b|\byolo|u-?net|\bresnet|efficientnet|mobilenet|densenet|\bvgg|transformer|\blstm|\brnn\b|\bgru\b|autoencoder|deeplab|faster r-?cnn|mask r-?cnn|segment anything|deep neural|\bgan\b|swin|detectron|\bvit\b|bi-?lstm|alexnet|googlenet|inception|transfer learning|graph neural|foundation model|large language model|\bllm|generative ai|grounding dino|diffusion').search(t)
    if dl_strict: out.append('Deep learning')
    if ml or (dl and not dl_strict): out.append('Machine learning')
    if M_PROC.search(t): out.append('Process / crop model')
    if M_RULE.search(t): out.append('Rule-based / fuzzy / optimisation')
    if M_STAT.search(t): out.append('Statistical / index-based')
    return '; '.join(out) if out else 'Not stated / descriptive'
# ---------- study type ----------
def study_type(r):
    t=r['Title']; ab=r['Abstract']; pt=r['Publication type']
    if pt=='review' or rx(r'\breview\b|systematic (review|literature)|scoping|meta-?(analysis|review)|state[- ]of[- ]the[- ]art|overview|roadmap|perspective|literature survey|bibliometric|a survey of|mini-?review|comprehensive (review|survey)|current (status|situation)|trends').search(t): return 'Review / synthesis'
    if pt=='data-paper' or rx(r'\bdata ?sets?\b|\bdatabase\b|image data|data (descriptor|paper|article)|annotated').search(t): return 'Dataset / data paper'
    if r['Primary domain']=='Adoption / enabling conditions' or rx(r'adoption|perception|willingness|readiness|acceptance|attitude|determinants|farmers\W+(perspective|view|preference)|policy|regulatory|impact of (participation|digital)|extension|entrepreneurial|behaviou?r').search(t): return 'Adoption, policy & socio-economic study'
    if rx(r'develop|design|prototype|implement|propos|novel|framework|algorithm|system\b|\bmodel\b|improved|enhanc|lightweight|approach|method|architecture|platform|tool|application|fabricat|construction').search(t): return 'Technical development (method, system or prototype)'
    return 'Applied analysis / case study'
# ---------- scale / evidence ----------
def scale(r,text):
    c=r['Country']
    if ';' in c or 'regional' in c.lower() or rx(r'southeast asia|south-?east asian|mainland|mekong (region|subregion)|asean|asia\b|global|tropical').search(r['Title']): return 'Regional / multi-country'
    if rx(r'national|nationwide|country-?(scale|wide|level)|whole country|across (indonesia|thailand|vietnam|malaysia|the philippines|myanmar|cambodia|laos)|entire (country|nation)').search(text): return 'National'
    if rx(r'district|regency|province|sub-district|river basin|\bbasin\b|\bdelta\b|watershed|catchment|\bcity\b|municipal|village|county|peninsular|island|\bstate of|region(al)?\b|landscape|lowland|highland|upland|\bcoastal').search(text): return 'Local (district / province / basin)'
    if rx(r'field[- ]?scale|\bplots?\b|\bfarms?\b|experimental|greenhouse|laborator|orchard|research (station|farm|center|centre)|nursery|plantation|\bparcel|\bleaf|\bleaves|\bfruit|\bpond|\bbarn|vertical farm|hydroponic|trial').search(text): return 'Field / farm / lab'
    return 'Not stated'
def stage(r,text):
    if r['Study type']=='Review / synthesis': return 'Review / synthesis'
    if rx(r'operational(ly)?|deployed|deployment|in production|commercial(ly)? (available|deployed|use|application)|used by farmers|rolled out|adopted by|scaled|service').search(text) and not rx(r'potential|could be|future work').search(r['Title']): 
        if rx(r'operational(ly)?|deployed|deployment|in production|rolled out|commercial(ly)? (deployed|use)|used by farmers').search(text): return 'Deployed / operational'
    if rx(r'field (trial|experiment|test|validation|data|measurement|campaign|survey|observation|sampl)|in[- ]situ|ground[- ]?(truth|reference|survey|data|observation|measurement|sampl)|in-field|real[- ]world|on-farm|farmers.? (field|plot)|field-based|field condition|natural condition|plantation (data|survey)|field investigation|sampling|collected (from|in) (the )?(field|farm|plantation)|measured (in|on) (the )?(field|farm)|validation (data|points|samples)|reference data|census').search(text): return 'Field-validated (ground data or field trial)'
    if rx(r'prototype|laborator|lab-scale|bench|simulat|benchmark|public(ly available)? dataset|proof[- ]of[- ]concept|controlled|test bed|testbed|training and testing|training set|test set|validation set|hold-?out|cross-?validation|k-fold|accuracy of|f1|map\b|precision and recall').search(text): return 'Prototype / lab / benchmark'
    return 'Analysis of existing data (no field validation stated)'
def multi_season(t): return 'Yes' if rx(r'(\d+|two|three|four|five|six|seven|eight|nine|ten|multi)[- ]?(year|season|growing season|crop cycle|cropping season|annual)|20[012]\d\s*(to|-|–|and|through)\s*20[0-3]\d|multi-?(temporal|year|season|annual)|decade|long-?term|interannual|inter-annual|\bseasons\b|consecutive (year|season)|historical (data|record)|time series|time-series|\d{2} years|(10|15|20|30)-year').search(t) else 'Not stated'
def multi_site(t): return 'Yes' if rx(r'(two|three|four|five|six|seven|eight|nine|ten|\d+)\s+(study |different |distinct |experimental |sampling )?(sites|locations|provinces|regions|farms|fields|districts|countries|plantations|areas|villages|cities|orchards|ponds|households|states|islands|regencies)|multi-?(site|location|region|country)|multiple (sites|locations|regions|provinces|farms|fields|countries|plantations)|across (sites|regions|provinces|countries|locations|southeast asia|asean|the (country|region))|transferab|generali[sz]|national|nationwide|southeast asia|regional|mekong|\bpeninsular|whole country').search(t) else 'Not stated'
def context(t):
    out=[]
    if rx(r'smallholder|small-?scale|small farm|small farmers|family farm|resource-poor|small-?holding|peasant|backyard|household').search(t): out.append('Smallholder / small-scale')
    if rx(r'\bestates?\b|industrial|large-?scale (plantation|farm|operation|producer)|commercial (farm|plantation|operation|producer|aquaculture|poultry)|agribusiness|corporate|company|plantation (company|management)|palm oil (mill|company|industry)|agro-?industr|feedlot|processing plant|factory').search(t): out.append('Large-scale / commercial')
    if rx(r'research (station|farm|center|centre|institute|plot)|experimental (farm|station|field|plot|site)|university|laborator|greenhouse (experiment|trial)|test ?bed|pilot (farm|plot)|demonstration (farm|plot)').search(t): out.append('Research station / lab')
    return '; '.join(out) if out else 'Not stated'
def cost(t):
    out=[]
    if rx(r'low[- ]cost|affordable|inexpensive|cheap|cost[- ]effective|budget|open[- ]source|frugal|economical|minimal cost|lower cost|cost saving|cost-saving|reduced cost|at low cost').search(t): out.append('Low-cost / open-source emphasised')
    if rx(r'cost[- ]benefit|economic (viability|feasibility|analysis|assessment|evaluation|advantage|benefit|impact|potential)|financial (feasibility|analysis|viability)|\broi\b|return on investment|profitab|payback|net present value|techno-?economic|willingness to pay|cost analysis|break-?even').search(t): out.append('Economic analysis')
    return '; '.join(out) if out else 'Not stated'
def open_data(t): return 'Yes' if rx(r'publicly available|open (dataset|data|access dataset)|open-source|github|data (is|are) available|released (the|a|our)|dataset (is|are) (available|released|provided)|we (release|provide|publish)|freely available|data availability|benchmark dataset|new dataset|dataset (of|for|containing|comprising|consisting)').search(t) else 'Not stated'
CROPS=[('Rice',r'\brice\b|paddy|oryza|padi\b|\bkhao\b|\bpadi\b'),('Oil palm',r'oil palm|palm oil|elaeis|\bffb\b|fresh fruit bunch|palm fruit|\bpalm tree|basal stem rot|ganoderma|bagworm|metisa|oil-palm'),('Rubber',r'rubber|hevea'),('Sugarcane',r'sugarcane|sugar cane|saccharum'),('Maize',r'\bmaize|\bcorn\b|zea mays'),('Cassava',r'cassava|manihot'),('Coffee',r'coffee|coffea|arabica|robusta'),('Cocoa',r'cocoa|cacao|theobroma'),('Durian',r'durian'),('Mango',r'mango'),('Banana/abaca',r'banana|abaca|musa\b|plantain'),('Pineapple',r'pineapple'),('Coconut',r'coconut|cocos nucifera|copra'),('Tea',r'\btea\b|camellia sinensis'),
 ('Vegetables',r'vegetable|tomato|chili|chilli|capsicum|lettuce|brassica|cabbage|onion|shallot|garlic|potato|cucumber|melon|eggplant|aubergine|kale|spinach|pak ?choi|mustard|bean sprout|okra|carrot|radish|gourd|pumpkin|ladyfinger|saffron|herb'),
 ('Fruit (other)',r'\bfruits?\b|citrus|orange|pomelo|lemon|dragon ?fruit|pitaya|rambutan|mangosteen|lychee|longan|jackfruit|papaya|guava|grape|watermelon|calamansi|apple|strawberry|pomegranate|avocado|betel|jujube|ber\b|salak|snake fruit'),
 ('Aquaculture',r'aquaculture|shrimp|\bfish|tilapia|seaweed|kappaphycus|crab|prawn|mariculture|pond culture|catfish|\boyster|cockle|sea ?cucumber'),
 ('Livestock/poultry',r'livestock|cattle|poultry|\bpig\b|swine|dairy|broiler|chicken|goat|\bcow\b|beef|buffalo|\bsheep\b|\bduck\b|\bbee\b|\bbees\b'),
 ('Other crops',r'soybean|peanut|groundnut|mungbean|mung bean|sweet potato|taro|kenaf|jute|cotton|tobacco|pepper|black pepper|vanilla|nutmeg|clove|cinnamon|ginger|turmeric|agarwood|mushroom|orchid|flower|ornamental|forage|pasture|sorghum|wheat|barley|bambara|legume|lemongrass|vetiver|stevia|hemp')]
CROPS=[(n,rx(p)) for n,p in CROPS]
def crop(r,text_title,text_abs):
    cur=r['Crop / commodity']
    if cur and cur!='General / multiple': return cur
    hits=[n for n,p in CROPS if p.search(text_title)]
    if len(hits)==1: return hits[0]
    if len(hits)>1: return 'Multiple crops'
    hits=[(n,len(p.findall(text_abs))) for n,p in CROPS if p.search(text_abs)]
    hits=[h for h in hits if h[1]>=2]
    if len(hits)==1: return hits[0][0]
    if len(hits)>1:
        hits.sort(key=lambda x:-x[1])
        return hits[0][0] if hits[0][1]>=2*hits[1][1] and hits[0][1]>=3 else 'Multiple crops'
    return 'General / not crop-specific'

# ================= stricter overrides =================
def _tag(pats,title,abstract,minabs=2):
    out=[]
    for n,p in pats:
        if p.search(title) or len(p.findall(abstract))>=minabs: out.append(n)
    return out
PLAT2=[
 ('Satellite optical', rx(r'sentinel-?2|landsat|\bmodis\b|planetscope|\bspot-?[5-7]\b|worldview|pleiades|avnir|\bviirs\b|proba-?v|\bprisma\b|satellite (imagery|image|data|remote)|optical (imagery|data|satellite)|earth observation|google earth engine|himawari|\baster\b|quickbird|ikonos|geoeye|cbers|gaofen|\bsatellites?\b|remote sensing')),
 ('Satellite SAR / radar', rx(r'sentinel-?1|\bsar\b|synthetic aperture|palsar|radarsat|terrasar|cosmo-?skymed|backscatter|\bradar\b')),
 ('Satellite climate / soil-moisture / lidar products', rx(r'\bsmap\b|\bgrace\b|\bgpm\b|\bchirps\b|\bera5|cygnss|\bgedi\b|icesat|trmm|reanalysis|gldas|gimms|\bsmos\b|amsr')),
 ('UAV / drone', rx(r'\buavs?\b|\buas\b|drones?\b|unmanned aerial|aerial (image|vehicle|photo|survey|platform)|quadcopter|multirotor')),
 ('Ground-based spectroscopy / hyperspectral', rx(r'near[- ]?infrared|\bnir\b|spectroscop|hyperspectral|spectrometer|vis-?nir|\bftir\b|\blibs\b|raman|e-?nose|electronic nose|fluorescence|x-?ray|ground[- ]penetrating|ion mobility|laser-induced|gc-?ms')),
 ('Camera / RGB imagery (field, handheld, smartphone)', rx(r'smartphone|mobile (phone|device|app)|\brgb\b|digital (image|camera)|camera|computer vision|machine vision|leaf images?|fruit images?|photograph|webcam|\byolo|stereo|thermal camera|street view')),
 ('IoT / wireless sensor network', rx(r'\biot\b|internet of things|wireless sensor|\bwsn\b|lora|zigbee|sensor node|microcontroller|arduino|esp32|esp8266|raspberry pi|\bgsm\b|\bmqtt|\bplc\b|data logger|telemetry|aiot')),
 ('Robot / vehicle platform', rx(r'robot|autonomous (vehicle|tractor|mobile|fleet|platform)|unmanned ground|\bugv\b|tractor|harvester|manipulator|walk-behind')),
 ('LiDAR / 3D laser scanning', rx(r'lidar|laser scanning|\btls\b|point cloud|structure-from-motion|photogrammetr')),
 ('Weather / climate station data', rx(r'weather (data|station)|meteorological (data|station)|climate (data|record)|station data|rainfall (data|record)|agroclimatic')),
 ('Survey / interview / records', rx(r'questionnaire|\bsurveys?\b|interview|focus group|respondent|farm records|statistical data|census|\bsem\b|structural equation|pls-sem')),
 ('GIS / geospatial data', rx(r'\bgis\b|geographic information|spatial (analysis|database)|\bdem\b|digital elevation')),
]
def platform(t, abstract=None):
    title,abstract=(t.split(' . ',1)+[''])[:2] if abstract is None else (t,abstract)
    out=_tag(PLAT2,title,abstract,2)
    # satellite words imply remote sensing: drop generic camera if satellite present and no strong camera cue in title
    if not out and rx(r'remote sensing|remotely sensed|earth observation|imagery').search(title+' '+abstract): out.append('Remote sensing (platform not specified)')
    if not out and rx(r'\\bimages?\\b|photograph|\\byolo|\\bcnn|convolutional').search(title+' '+abstract[:600]) and _DL.search(title+' '+abstract): out.append('Camera / RGB imagery (field, handheld, smartphone)')
    if 'Satellite optical' in out and 'Camera / RGB imagery (field, handheld, smartphone)' in out and not rx(r'smartphone|camera|rgb|yolo|street view').search(title): out.remove('Camera / RGB imagery (field, handheld, smartphone)')
    return '; '.join(out) if out else 'Not stated'
_DL=rx(r'deep learning|convolutional|\bcnns?\b|\byolo|u-?net|\bresnet|efficientnet|mobilenet|densenet|\bvgg|transformer|\blstm|\brnn\b|\bgru\b|autoencoder|deeplab|faster r-?cnn|mask r-?cnn|segment anything|deep neural|\bgan\b|swin|detectron|\bvit\b|bi-?lstm|alexnet|googlenet|inception|transfer learning|graph neural|foundation model|large language model|\bllm|generative ai|grounding dino|recurrent neural|\bdnn\b')
_ML=rx(r'machine learning|random forest|\bsvm|support vector|xgboost|gradient boost|\bgbdt|\bgbm\b|decision tree|\bcart\b|k-?nn|k-nearest|naive bayes|logistic regression|artificial neural|\bann\b|neural network|\bmlp\b|multi-?layer perceptron|extreme learning|\belm\b|ensemble learning|k-?means|lightgbm|catboost|adaboost|\bpls-?r\b|partial least squares|supervised classification|maximum likelihood classif|gaussian process|\bsvr\b|self-organi[sz]ing map|stacking|bagging|reinforcement learning|automl|data mining|neuro-fuzzy|\banfis\b|artificial intelligence|\bai\b|\bml\b|\bgeobia|\bobia\b')
def methods(title,abstract):
    t=title+' . '+abstract; out=[]
    dl=bool(_DL.search(t)); ml=bool(_ML.search(t))
    classical=rx(r'random forest|\\bsvm|support vector|xgboost|gradient boost|\\bgbdt|decision tree|\\bcart\\b|k-?nn|k-nearest|naive bayes|logistic regression|extreme learning|\\belm\\b|k-?means|lightgbm|catboost|adaboost|\\bpls-?r\\b|partial least squares|gaussian process|\\bsvr\\b|self-organi[sz]ing|stacking|bagging|\\bann\\b|artificial neural|\\bmlp\\b|multi-?layer perceptron|neuro-fuzzy|anfis').search(t)
    if dl: out.append('Deep learning')
    if ml and (classical or not dl): out.append('Machine learning')
    if M_PROC.search(t): out.append('Process / crop model')
    if M_RULE.search(t): out.append('Rule-based / fuzzy / optimisation')
    if M_STAT.search(t): out.append('Statistical / index-based')
    return '; '.join(out) if out else 'Not stated / descriptive'
def study_type(r):
    t=r['Title']; pt=r['Publication type']
    if pt=='review' or rx(r'\breview\b|systematic (review|literature)|scoping|meta-?(analysis|review)|state[- ]of[- ]the[- ]art|roadmap|literature survey|bibliometric|a survey of|mini-?review|comprehensive (review|survey)|current (status|situation) (of|in)').search(t): return 'Review / synthesis'
    if pt=='data-paper' or rx(r'\bdata ?sets?\b|\bdatabase\b|image data|data (descriptor|paper|article)|annotated').search(t): return 'Dataset / data paper'
    if r['Primary domain']=='Adoption / enabling conditions' or rx(r'adoption|perception|willingness|readiness|acceptance|attitude|usability|determinants|farmers\W+(perspective|view|preference)|policy|regulatory|impact of (participation|digital)|extension|entrepreneurial|behaviou?r').search(t): return 'Adoption, policy & socio-economic study'
    if rx(r'develop|design|prototype|implement|propos|novel|framework|algorithm|system\b|\bmodel\b|improved|enhanc|lightweight|approach|method|architecture|platform|tool|application|fabricat|construction').search(t): return 'Technical development (method, system or prototype)'
    if rx(r'\\b(develops?|developed|designs?|designed|propos(e|es|ed)|presents? (a|an|the) (new|novel)|implement(s|ed)|constructed|fabricated|built)\\b').search(r['Abstract'][:350]): return 'Technical development (method, system or prototype)'
    return 'Applied analysis / case study'
def stage(r,text):
    if r['Study type']=='Review / synthesis': return 'Review / synthesis'
    text=rx(r'deployed (on|to|onto|in) (an? )?(edge|mobile|device|raspberry|microcontroller|smartphone|jetson|embedded|cloud|server)|deployment (on|to) (edge|mobile|device)').sub('',text)
    if rx(r'deployed|deployment|operational (system|use|service|monitoring|application)|commercial(ly)? (deployed|use|application)|in production|rolled out|adopted by farmers|used by farmers|real-world (deployment|use)').search(text): return 'Deployed / operational'
    if rx(r'field (trial|experiment|test|validation|data|measurement|campaign|survey|observation|sampling)|in[- ]situ|ground[- ]?(truth|reference|survey|data|observation|measurement)|in-field|real[- ]world|on-farm|field-based|field condition|natural condition|collected (from|in) (the )?(field|farm|plantation)|field investigation|farmers.? (field|plot)').search(text): return 'Field-validated (ground data or field trial)'
    if rx(r'prototype|laborator|lab-scale|bench|simulat|public(ly available)? dataset|proof[- ]of[- ]concept|controlled|test ?bed').search(text): return 'Prototype / lab / benchmark'
    return 'Existing data analysis (no field validation stated)'
def scale(r,text):
    c=r['Country']
    if ';' in c or 'regional' in c.lower() or rx(r'southeast asia|south-?east asian|mainland|mekong (region|subregion)|asean|\bglobal').search(r['Title']): return 'Regional / multi-country'
    if rx(r'national|nationwide|country-?(scale|wide|level)|whole country|across (indonesia|thailand|vietnam|malaysia|the philippines|myanmar|cambodia|laos)|entire (country|nation)').search(text): return 'National'
    if rx(r'district|regency|province|sub-district|river basin|\bbasin\b|\bdelta\b|watershed|catchment|\bcity\b|municipal|village|county|peninsular|\bisland').search(text): return 'Local (district / province / basin)'
    if rx(r'field[- ]?scale|\bplots?\b|\bfarms?\b|experimental|greenhouse|laborator|orchard|research (station|farm|center|centre)|nursery|plantation|\bparcel|\bleaf|\bleaves|\bfruit|\bpond|vertical farm|hydroponic|trial').search(text): return 'Field / farm / lab'
    return 'Not stated'
def multi_season(t): return 'Yes' if rx(r'(\d+|two|three|four|five|six|seven|eight|nine|ten)[- ]?(year|season|growing season|crop cycle|cropping season)s?\b|20[012]\d\s*(to|-|–|and|through)\s*20[0-3]\d|multi-?(year|season|annual)|decade|long-?term|inter-?annual|consecutive (year|season)|\d{2} years').search(t) else 'Not stated'
def multi_site(t): return 'Yes' if rx(r'(two|three|four|five|six|seven|eight|nine|ten|\d+)\s+(study |different |distinct |experimental |sampling )?(sites|locations|provinces|regions|farms|fields|districts|countries|plantations|areas|villages|cities|orchards|ponds|households|states|islands|regencies)|multi-?(site|location|region|country)|multiple (sites|locations|regions|provinces|farms|fields|countries|plantations)|across (sites|regions|provinces|countries|locations)|transferab').search(t) else 'Not stated'

# ================= final overrides (v3) =================
def study_type(r):
    t=r['Title']; ab=r['Abstract']; pt=r['Publication type']
    if pt=='review' or rx(r'\breview\b|systematic (review|literature)|scoping|meta-?(analysis|review)|state[- ]of[- ]the[- ]art|roadmap|literature survey|bibliometric|a survey of|mini-?review|comprehensive (review|survey)|current (status|situation) (of|in)').search(t): return 'Review / synthesis'
    if rx(r'\bthis (review|systematic review|scoping review)|\bwe review|systematic(ally)? review|literature review|meta-analysis|this (article|paper|study) (reviews|surveys the literature)|review evaluates|review examines|^reviews?\b').search(ab[:600]): return 'Review / synthesis'
    if pt=='data-paper' or rx(r'\bdata ?sets?\b|\bdatabase\b|image data|data (descriptor|paper|article)|annotated').search(t): return 'Dataset / data paper'
    if r['Primary domain']=='Adoption / enabling conditions' or rx(r'adoption|perception|willingness|readiness|acceptance|attitude|usability|determinants|farmers\W+(perspective|view|preference)|policy|regulatory|impact of (participation|digital)|extension|entrepreneurial|behaviou?r|economic (advantage|analysis|viability)|cost-?benefit').search(t): return 'Adoption, policy & socio-economic study'
    if rx(r'develop|design|prototype|implement|propos|novel|framework|algorithm|system\b|\bmodel\b|improved|enhanc|lightweight|approach|method|architecture|platform|tool|application|fabricat|construction').search(t): return 'Technical development (method, system or prototype)'
    if rx(r'\b(develops?|developed|designs?|designed|propos(e|es|ed)|presents? (a|an) (new|novel)|implement(s|ed)|constructed|fabricated|built)\b').search(ab[:350]): return 'Technical development (method, system or prototype)'
    return 'Applied analysis / case study'
def stage(r,text):
    if r['Study type']=='Review / synthesis': return 'Review / synthesis'
    if rx(r'field (trial|experiment|test|validation|data|measurement|campaign|survey|observation|sampling)|in[- ]situ|ground[- ]?(truth|reference|survey|data|observation|measurement)|in-field|real[- ]world|real field|on-farm|field-based|field condition|natural condition|collected (from|in) (the )?(field|farm|plantation)|field investigation|farmers.? (field|plot)|commercial (farm|plantation)|deployed (in|on) (the )?(farm|field|plantation)|pilot').search(text): return 'Field data or field trial stated'
    if rx(r'prototype|laborator|lab-scale|bench|simulat|public(ly available)? dataset|proof[- ]of[- ]concept|controlled|test ?bed').search(text): return 'Lab / prototype / benchmark data'
    return 'Not stated in abstract'
def _count_crop(text):
    return {n:len(p.findall(text)) for n,p in CROPS if p.search(text)}
def crop(r,t,a):
    th=[n for n,p in CROPS if p.search(t)]
    if len(th)==1: return th[0]
    if len(th)>1: return 'Multiple crops'
    c=_count_crop(a); c={k:v for k,v in c.items() if v>=2}
    if c:
        top=sorted(c.items(),key=lambda x:-x[1])
        if len(top)==1 or top[0][1]>=2*top[1][1]: return top[0][0]
        return 'Multiple crops'
    cur=r['Crop / commodity']
    return cur if cur and cur not in ('General / multiple',) else 'General / not crop-specific'
