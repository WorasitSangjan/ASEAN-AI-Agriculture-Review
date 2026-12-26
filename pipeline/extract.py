import re, html, pandas as pd
def rx(p): return re.compile(p, re.I)
MODELS=[('YOLO',r'\byolo[\s-]?(?:v)?(\d+)?'),('Faster R-CNN',r'faster[\s-]?r-?cnn'),('Mask R-CNN',r'mask[\s-]?r-?cnn'),('SSD',r'\bssd\b|single shot'),('RT-DETR / DETR',r'\brt-?detr\b|\bdetr\b'),('EfficientDet',r'efficientdet'),
('U-Net',r'u-?net'),('DeepLab',r'deeplab'),('SegFormer',r'segformer'),('SAM',r'segment anything'),('ResNet',r'resnet'),('VGG',r'\bvgg'),('DenseNet',r'densenet'),('EfficientNet',r'efficientnet'),('MobileNet',r'mobilenet'),('Inception / GoogLeNet',r'inception|googlenet'),('AlexNet',r'alexnet'),('ConvNeXt',r'convnext'),('Vision Transformer',r'vision transformer|\bvit\b|swin transformer|\bswin\b'),('Transformer',r'\btransformer'),('CNN',r'\bcnns?\b|convolutional neural|convnet'),('LSTM / GRU',r'\blstm\b|\bgru\b|long short-term'),('RNN',r'\brnn\b|recurrent neural'),('GAN',r'\bgans?\b|generative adversarial'),('Autoencoder',r'autoencoder'),('Graph neural network',r'graph neural|\bgnn\b|\bgcn\b'),('Federated learning',r'federated'),('Large language model',r'\bllms?\b|large language model|\bgpt\b|chatgpt'),('ANN / MLP',r'\bann\b|\bmlp\b|artificial neural network|multi-?layer perceptron|backpropagation|neural network'),
('SEM / PLS-SEM',r'\bsem\b|structural equation|pls-?sem'),('Random Forest',r'random forests?|\brf\b regress|\brf\b classif'),('SVM / SVR',r'support vector|\bsvm\b|\bsvr\b'),('XGBoost',r'xgboost|extreme gradient'),('LightGBM',r'lightgbm|light gradient'),('Gradient boosting',r'gradient boost|\bgbm\b|\bgbdt\b|adaboost|catboost'),('Decision tree / CART',r'decision tree|\bcart\b|\bc4\.5|\bj48\b'),('k-NN',r'\bk-?nn\b|nearest neighbo'),('Naive Bayes',r'naive bayes|naïve bayes'),('Logistic regression',r'logistic regression'),('Regression (linear / multiple)',r'multiple (linear )?regression|linear regression|\bmlr\b'),('PLS / PLSR',r'\bpls\b|\bplsr\b|partial least'),('Gaussian process',r'gaussian process'),('Extreme learning machine',r'extreme learning machine|\belm\b'),('K-means / clustering',r'k-?means|fuzzy c-?means|clustering|\bdbscan\b'),('PCA / LDA',r'\bpca\b|principal component|\blda\b|linear discriminant'),('Fuzzy logic',r'fuzzy'),('Genetic / swarm optimisation',r'genetic algorithm|particle swarm|\bpso\b|\bnsga|swarm optim|ant colony'),('Reinforcement learning',r'reinforcement learning'),('Transfer learning',r'transfer learning|fine-?tun'),('Ensemble / stacking',r'ensemble|stacking|bagging'),('Auto ML',r'automl|automated machine learning|\btpot\b'),('ARIMA / time series',r'\barima\b|sarima|time[- ]series forecasting'),('Bayesian',r'bayesian'),('Explainable AI (SHAP / Grad-CAM)',r'\bshap\b|grad-?cam|\blime\b|explainable|interpretable'),
('Process / crop model (APSIM, DSSAT, AquaCrop, ORYZA, WOFOST, SWAT)',r'apsim|dssat|aquacrop|\boryza\b(?!\s+sativa)|wofost|\bswat\b|simriw|cropwat'),('Google Earth Engine',r'google earth engine|\bgee\b')]
MODELS=[(n,rx(p)) for n,p in MODELS]
SENS=[('Sentinel-2',r'sentinel-?\s?2'),('Sentinel-1 (SAR)',r'sentinel-?\s?1'),('Sentinel-3',r'sentinel-?\s?3'),('Landsat',r'landsat'),('MODIS',r'\bmodis\b'),('VIIRS / nighttime lights',r'viirs|nighttime light|night-?time light'),('PlanetScope / Planet',r'planetscope|planet labs|\bplanet\b imagery'),('WorldView / Pleiades / SPOT',r'worldview|pleiades|\bspot-?[5-7]\b|quickbird|ikonos|geoeye'),('ALOS PALSAR / L-band SAR',r'palsar|\balos\b|l-band'),('RADARSAT / TerraSAR / COSMO',r'radarsat|terrasar|cosmo-?skymed'),('GEDI / ICESat lidar',r'\bgedi\b|icesat'),('SMAP / SMOS / CYGNSS soil moisture',r'\bsmap\b|\bsmos\b|cygnss|ascat'),('PROBA-V / PRISMA / EnMAP hyperspectral sat.',r'proba-?v|prisma (hyperspectral|satellite|image|data|mission)|hyperspectral (data |images? )?(from|of) prisma|enmap|hyperion'),('Himawari / GOES / geostationary',r'himawari|goes-?\d'),('Rainfall / climate products (CHIRPS, GPM, TRMM, ERA5)',r'chirps|\bgpm\b|\btrmm\b|\bpersiann|era-?5|\bgldas\b|terraclimate|\bnasa power\b'),('SRTM / DEM',r'\bsrtm\b|\bdem\b|digital elevation'),('Google Street View / Mapillary',r'street view'),
('UAV: multispectral',r'(uav|drone|unmanned|uas)[^.]{0,80}multispectral|multispectral[^.]{0,60}(uav|drone|unmanned|uas)'),('UAV: RGB',r'(uav|drone|unmanned|uas)[^.]{0,60}\brgb\b|\brgb\b[^.]{0,60}(uav|drone|unmanned|uas)|aerial (image|photo)'),('UAV: hyperspectral',r'(uav|drone|unmanned|uas)[^.]{0,80}hyperspectral|hyperspectral[^.]{0,60}(uav|drone|unmanned|uas)'),('UAV: thermal',r'(uav|drone|unmanned|uas)[^.]{0,80}thermal|thermal[^.]{0,60}(uav|drone|unmanned|uas)'),('UAV: LiDAR / photogrammetry',r'(uav|drone|unmanned)[^.]{0,80}(lidar|photogramm|point cloud|structure[- ]from[- ]motion)'),('DJI drone',r'\bdji\b|phantom|mavic|matrice|inspire'),
('Terrestrial / handheld LiDAR',r'terrestrial laser|\btls\b|handheld lidar|ground-based lidar'),('NIR / Vis-NIR spectroscopy',r'near[- ]infrared|\bnir\b|vis-?nir|nirs\b'),('Hyperspectral (ground / lab)',r'hyperspectral'),('Raman / FTIR / LIBS / XRF',r'raman|\bftir\b|\blibs\b|laser-induced|\bxrf\b|x-ray fluorescence'),('Electronic nose / tongue',r'e-nose|electronic nose|electronic tongue'),('GC-MS / NMR / isotope',r'gc-?ms|\bnmr\b|isotope|chromatograph'),('RGB / smartphone camera',r'smartphone|mobile phone|digital camera|\brgb\b'),('Stereo / depth / RGB-D camera',r'stereo|depth camera|rgb-?d|realsense|kinect'),('Thermal camera',r'thermal (camera|image|imag)|infrared thermograph'),('Microscope / lab imaging',r'microscop'),('Acoustic / sound sensor',r'acoustic|knocking sound|ultrasonic'),('Wireless sensor network / IoT sensors',r'\biot\b|internet of things|wireless sensor|\bwsn\b|sensor node'),('LoRa / LoRaWAN',r'\blora(wan)?\b'),('Soil / water sensors (moisture, EC, pH, NPK)',r'soil moisture sensor|soil sensor|\bec sensor|ph sensor|npk sensor|capacitive|tdr\b'),('Weather station / meteorological data',r'weather station|meteorological (data|station)|climate data|rainfall data'),('GPS / GNSS / RTK',r'\bgps\b|\bgnss\b|\brtk\b'),('Radar / ground-penetrating / resistivity',r'ground[- ]penetrating|\bgpr\b|resistivity'),('Survey / interviews / questionnaire',r'questionnaire|interview|respondents?|focus group|farmers? (were )?surveyed|household survey|survey of|surveyed|structured survey|online survey|field survey of farmers'),('Cloud / web platform',r'cloud (computing|platform|server|storage|-based|service|database)|web[- ]based|web application|dashboard')]
HW=[('Raspberry Pi',r'raspberry'),('Arduino',r'arduino'),('ESP32 / ESP8266 / NodeMCU',r'esp-?32|esp-?8266|nodemcu'),('NVIDIA Jetson',r'jetson'),('Microcontroller (STM32, Cortex-M, Pico)',r'stm32|cortex-?m|microcontroller|tinyml'),('Smartphone / Android app',r'android|smartphone|mobile app|mobile-based|mobile application|\bios\b'),('Web app / dashboard',r'web[- ]based|web application|web app|dashboard|website'),('Telegram / chatbot',r'telegram|chatbot'),('Solar-powered',r'solar[- ]powered|solar panel|photovoltaic'),('Edge / on-device inference',r'\bedge (device|computing|ai|inference|deployment|gpu|platform|node)s?\b|on-device|embedded (system|device|board|platform)')]
SENS=[(n,rx(p)) for n,p in SENS]; HW=[(n,rx(p)) for n,p in HW]
LOC=['Mekong Delta','Red River Delta','Central Highlands','Dak Lak','Dak Nong','An Giang','Can Tho','Ca Mau','Ben Tre','Soc Trang','Tien Giang','Kien Giang','Hanoi','Ho Chi Minh','Thai Nguyen','Ninh Thuan','Binh Thuan','Lam Dong','Quang Tri','Thanh Hoa','Nghe An','Vinh Linh','Ha Tinh','Thai Binh','Nam Dinh','Hau Giang','Long An','Dong Thap',
'Java','West Java','East Java','Central Java','Sumatra','North Sumatra','South Sumatra','West Sumatra','Riau','Jambi','Aceh','Lampung','Kalimantan','West Kalimantan','Central Kalimantan','East Kalimantan','Sulawesi','South Sulawesi','Bali','Lombok','Papua','Yogyakarta','Bogor','Bandung','Indramayu','Karawang','Subang','Malang','Banyuwangi','Jember','Kediri','Medan','Jakarta','Banten','Nusa Tenggara','Kuala Lumpur',
'Sabah','Sarawak','Johor','Kedah','Perak','Selangor','Kelantan','Terengganu','Pahang','Perlis','Penang','Negeri Sembilan','Melaka','Peninsular Malaysia','Borneo','Langkawi',
'Chiang Mai','Chiang Rai','Phayao','Lampang','Khon Kaen','Nakhon Ratchasima','Ubon Ratchathani','Isan','Northeast Thailand','Northern Thailand','Southern Thailand','Central Thailand','Chao Phraya','Suphan Buri','Nakhon Sawan','Phitsanulok','Kanchanaburi','Chonburi','Rayong','Chanthaburi','Surat Thani','Krabi','Songkhla','Nakhon Si Thammarat','Pattani','Bangkok','Buriram','Udon Thani','Sakon Nakhon','Roi Et','Maha Sarakham','Surin','Sisaket','Chachoengsao','Pathum Thani','Ayutthaya','Prachuap Khiri Khan','Ranong','Chumphon','Phetchaburi','Ratchaburi','Nakhon Pathom','Saraburi','Lopburi','Kamphaeng Phet','Uttaradit','Sukhothai','Mae Hong Son','Loei','Nong Khai',
'Luzon','Mindanao','Visayas','Nueva Ecija','Laguna','Iloilo','Davao','Cebu','Bohol','Leyte','Isabela','Pangasinan','Bulacan','Cagayan','Ilocos','Palawan','Mindoro','Negros','Panay','Caraga','Bicol','Metro Manila','Batangas','Tarlac','Pampanga',
'Ayeyarwady','Irrawaddy','Yangon','Mandalay','Shan State','Rakhine','Bago','Sagaing','Magway','Kachin','Kayin','Tanintharyi','Naypyidaw',
'Vientiane','Savannakhet','Champasak','Luang Prabang','Xayabury','Bolikhamxay','Khammouane','Oudomxay','Houaphan',
'Battambang','Siem Reap','Kampong','Kampot','Phnom Penh','Tonle Sap','Prey Veng','Takeo','Kandal','Banteay Meanchey','Pursat','Kratie','Mondulkiri','Ratanakiri',
'Tutong','Belait','Dili','Greater Mekong']
LOCR=[(n,rx(r'\b'+re.escape(n)+r'\b')) for n in LOC]
def uniq(seq):
    o=[]
    for x in seq:
        if x not in o: o.append(x)
    return o
def models(t):
    out=[]
    for n,p in MODELS:
        if not p.search(t): continue
        if n=='YOLO':
            for mm in p.finditer(t):
                v=mm.group(1); out.append('YOLOv'+v if v else 'YOLO')
            if any(x.startswith('YOLOv') for x in out) and 'YOLO' in out: out=[x for x in out if x!='YOLO']
        else: out.append(n)
    out=uniq(out)
    if 'SEM / PLS-SEM' in out and 'PLS / PLSR' in out: out.remove('PLS / PLSR')
    if 'CNN' in out and any(x in out for x in ['ResNet','VGG','DenseNet','EfficientNet','MobileNet','U-Net','DeepLab','AlexNet','Inception / GoogLeNet','ConvNeXt']): out.remove('CNN')
    return '; '.join(out)
def sensors(t): return '; '.join(n for n,p in SENS if p.search(t))
def hardware(t): return '; '.join(n for n,p in HW if p.search(t))
def locs(t):
    f=[n for n,p in LOCR if p.search(t)]
    drop={a for a in f for b in f if a!=b and a in b}
    return '; '.join([x for x in f if x not in drop][:5])
MET=rx(r'((?:overall |average |mean |test |validation |classification |detection |prediction |mapping )?accuracy|f1(?:[- ]?score)?|\bmap(?:@?\s?0?\.5)?\b|\bmap50\b|precision|recall|r\s?2|r²|r-squared|coefficient of determination|rmse|mae|\bmape\b|kappa|\bauc\b|\biou\b|\bmiou\b|\bnse\b)\s*(?:\(\w+\)\s*)?(?:of|=|was|were|:|reached|achieved|up to|to|at|\(|reaching|ranging from|from)?\s*(?:about |approximately |over |above )?(-?\d+(?:[.,]\d+)?\s?%?)')
NORM={'f1-score':'F1','f1':'F1','f1 score':'F1','r2':'R²','r²':'R²','r 2':'R²','r-squared':'R²','coefficient of determination':'R²','rmse':'RMSE','mae':'MAE','mape':'MAPE','kappa':'Kappa','auc':'AUC','iou':'IoU','miou':'mIoU','nse':'NSE','precision':'Precision','recall':'Recall','map':'mAP','map50':'mAP50'}
def metrics(t):
    out=[]
    for m in MET.finditer(t):
        k=m.group(1).lower().strip(); k=re.sub(r'^(overall|average|mean|test|validation|classification|detection|prediction|mapping) ','',k)
        name='Accuracy' if 'accuracy' in k else NORM.get(k,NORM.get(k.replace('@0.5','').strip(),k.upper()))
        v=m.group(2).replace(',','.').strip()
        try: num=float(v.rstrip('% '))
        except: continue
        if name in ('Accuracy','Precision','Recall','F1','mAP','mAP50','IoU','mIoU') and not v.endswith('%') and num>1.0001: v=v+'%'
        if name in ('R²','Kappa','AUC','NSE') and num>1.0001 and not v.endswith('%'): continue
        s=f'{name} {v}'
        if s not in out: out.append(s)
        if len(out)>=4: break
    return '; '.join(out)
def deploy(t,studytype):
    if studytype.startswith('Review'): return 'Review (no deployment)'
    if studytype.startswith('Dataset'): return 'Dataset release'
    if studytype.startswith('Adoption'): return 'Survey / policy study (no deployment)'
    f=[]
    if rx(r'mobile app|android|smartphone app|mobile-based|mobile application|ios app|smartphone-based').search(t): f.append('Mobile app')
    if rx(r'web[- ]based|web application|web app|dashboard|web platform|website|webgis|web gis|online platform').search(t): f.append('Web app / platform')
    if rx(r'\bedge (device|computing|ai|inference|deployment|gpu|platform|node)s?\b|raspberry|jetson|on-device|embedded (system|device|board)|microcontroller|tinyml|esp32|arduino|real-?time').search(t): f.append('Edge / embedded / real-time')
    if not f and rx(r'prototype|developed a (system|device)|design and (implementation|development)|testbed').search(t): f.append('Prototype')
    if rx(r'field (test|trial|experiment|validation|deploy|implement)|in-?field|on-?farm|pilot').search(t): f.append('Field-tested')
    if not f and rx(r'laborator|in vitro|benchmark|publicly available dataset|simulation').search(t): f.append('Lab / benchmark / simulation')
    return '; '.join(f) if f else 'Not stated'
DS=rx(r'(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s?(k|thousand|million)?\s+(?:high[- ]resolution\s+|annotated\s+|labell?ed\s+|field\s+|leaf\s+|fruit\s+|raw\s+|original\s+|training\s+|rgb\s+|drone\s+|uav\s+|satellite\s+|aerial\s+)?(images?|photographs?|photos|samples?|plots?|fields?|farms?|farmers|households|respondents|participants|trees|plants|leaves|scenes|records|observations|data points|years|seasons|stations|sites|ponds|pigs|cattle|cows|chickens|fish|bunches|fruits?)\b')
def datasize(t):
    out=[]
    for m in DS.finditer(t):
        n=m.group(1); unit=m.group(3).lower()
        try: val=float(n.replace(',',''))
        except: continue
        if unit in ('years','seasons') and (val>40 or val<2): continue
        if val<3 and unit not in ('years','seasons'): continue
        s=f"{n}{(' '+m.group(2)) if m.group(2) else ''} {unit}"
        if s not in out: out.append(s)
        if len(out)>=3: break
    return '; '.join(out)
CUE_AIM=rx(r'\b(this (study|paper|research|work|article|review|investigation)|we |the (aim|objective|purpose|goal) (of|is|was)|aims? to|objectives?|purpose of|investigat|propos|develop|evaluat|examin|assess|explor|present|compar|analy[sz]|identif|design|conduct|review)')
BACK=rx(r'^(rice|oil palm|palm oil|coffee|durian|agricultur|climate|farming|food|the )[^.]{0,80}\b(is|are|has|have|plays|play|remains|represents|contributes)\b')
CUE_RES=rx(r'(result|achiev|accura|outperform|showed|shows|demonstrat|found|reveal|indicat|reached|obtained|improv|\br\s?2\b|r²|rmse|f1|map\b|\d+(\.\d+)?\s?%)')
STRONG=rx(r'\b(this (study|paper|research|work|article|review|investigation)|we (propose|present|develop|evaluat|examin|assess|investigat|compar|analy|design|conduct|introduc|explor|aim|use|built|apply|applied|implement|test|identif|map|estimat|quantif|surveyed|interview)|the (aim|objective|purpose|goal) (of|is|was)|aims? to|(was|were|is|are) (developed|proposed|evaluated|designed|compared|examined|investigated|assessed|conducted))')
FUT=rx(r'^(future|further|additional|more research|this (study|research) (can|could|may) help|these (findings|results) (can|could|may|will)|the (findings|results) (can|could|may|will)|it is (recommended|suggested)|strengthening|policymakers)|future (research|work|studies)|recommend')
def sents(t):
    t=re.sub(r'\s+',' ',t).strip()
    t=re.sub(r'^(abstract|background|context|purpose|objective|aim)[:.]\s*','',t,flags=re.I)
    s=re.split(r'(?<=[.!?])\s+(?=[A-Z0-9(])',t)
    return [x.strip() for x in s if len(x.strip())>25]
def trim(s,n=320):
    return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+' …'
def aim_result(abs_):
    S=sents(abs_)
    if not S: return '',''
    aim=''
    for x in S[:7]:
        if STRONG.search(x) and not BACK.search(x): aim=x; break
    if not aim:
        for x in S[:6]:
            if CUE_AIM.search(x) and not BACK.search(x): aim=x; break
    if not aim: aim=S[0]
    res=''
    for x in reversed(S):
        if x!=aim and not FUT.search(x) and CUE_RES.search(x) and re.search(r'\d|outperform|best|highest|significant|higher|lower|improv',x,re.I): res=x; break
    return trim(aim),trim(res)
