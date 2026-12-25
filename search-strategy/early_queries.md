# Early queries (until May 2026)

Topic queries used in Web of Science and Scopus to start the database. Everything they found was later checked with the same rules as the other records.

## Set A: IoT and In-Field Sensing

**A1: Core IoT + SEA** (Web of Science / Scopus)

```
TS = ("Internet of Things" OR "IoT" OR "wireless sensor" OR "smart sensor"
      OR "microcontroller" OR "Arduino" OR "Raspberry Pi" OR "LoRa"
      OR "MQTT" OR "edge computing" OR "in-field sensor")
AND TS = (agriculture OR farm* OR crop OR rice OR "soil monitoring"
          OR "irrigation" OR "precision agriculture")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR Myanmar OR Cambodia
          OR Laos OR Singapore OR Brunei)
```

**A2: Low-cost sensing**

```
TS = ("low-cost sensor*" OR "affordable sensor*" OR "cheap sensor*"
      OR "low-power sensor*" OR "WSN" OR "wireless sensor network")
AND TS = (agriculture OR "crop monitoring" OR "soil moisture"
          OR "weather station" OR "microclimate")
AND TS = ("developing countr*" OR "smallholder*" OR "Southeast Asia"
          OR Indonesia OR Vietnam OR Thailand OR Malaysia)
```

**A3: Smart greenhouse / controlled environment IoT**

```
TS = ("smart greenhouse" OR "greenhouse automation" OR "controlled environment"
      OR "hydroponic*" OR "vertical farm*" OR "indoor farm*")
AND TS = ("Internet of Things" OR IoT OR sensor OR Arduino OR "Raspberry Pi")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR Myanmar OR Singapore)
```

## Set B: Robotics and Automation

**B1: Agricultural robots and tropical crops**

```
TS = (robot* OR "autonomous vehicle" OR "unmanned ground vehicle" OR UGV
      OR "automated sprayer" OR "harvest robot*" OR "picking robot*"
      OR "agricultural mechanization" OR "farm automation")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "tropical crop*"
          OR rice OR "oil palm" OR sugarcane OR durian OR mango
          OR banana OR rubber OR cassava)
```

**B2: Small-scale mechanization** *(early searches only; drone-sprayer studies are out of scope)*

```
TS = ("low-cost robot*" OR "affordable robot*" OR "simple robot*"
      OR "small-scale mechanization" OR "mini tractor" OR "power tiller"
      OR "drone sprayer" OR "UAV sprayer")
AND TS = ("smallholder*" OR "small farm*" OR "developing countr*"
          OR "Southeast Asia" OR Indonesia OR Vietnam OR Thailand)
```

## Set C: AI Models and Data Analytics

**C1: Lightweight / edge AI for agriculture**

```
TS = ("TensorFlow Lite" OR "edge AI" OR "edge computing" OR "on-device"
      OR "lightweight model*" OR "model compression" OR "pruning"
      OR "quantization" OR "mobile deep learning" OR "MobileNet"
      OR "EfficientNet" OR "YOLO" OR "YOLOv*")
AND TS = (agriculture OR farm* OR crop OR "plant disease" OR "pest detect*"
          OR "yield predict*" OR "crop classif*")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "developing countr*"
          OR "low-resource" OR "resource-constrained")
```

**C2: Decision support systems and mobile AI tools for farmers**

```
TS = ("decision support system*" OR "DSS" OR "advisory system*"
      OR "mobile application" OR "smartphone app*" OR "farmer app*"
      OR "digital advisory" OR "AI advisory")
AND TS = (agriculture OR farm* OR crop OR rice OR "pest management"
          OR "disease management" OR "fertilizer" OR "irrigation")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "developing countr*"
          OR smallholder*)
```

**C3: Open-source ML/DL platforms in agricultural research**

```
TS = ("open-source" OR "open source" OR GitHub OR "Google Earth Engine"
      OR "OpenDroneMap" OR "BreedBase" OR "FieldBook"
      OR "scikit-learn" OR "PyTorch" OR "Keras" OR "R package")
AND TS = (agriculture OR "crop monitoring" OR phenotyp* OR "remote sensing"
          OR "yield estimation" OR "disease detection")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "developing countr*")
```

## Set D: HTP and Controlled Environments

**D1: HTP / plant phenotyping**

```
TS = ("high-throughput phenotyp*" OR "HTP" OR "plant phenotyp*"
      OR "UAV phenotyp*" OR "field phenotyp*" OR "image-based phenotyp*")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR Myanmar OR "tropical crop*")
```

**D2: AI in controlled environment agriculture**

```
TS = ("controlled environment agriculture" OR "plant factory"
      OR "greenhouse" OR "hydroponic*" OR "aeroponic*"
      OR "vertical farm*" OR "indoor cultivation")
AND TS = ("machine learning" OR "deep learning" OR "artificial intelligence"
          OR "computer vision" OR "image processing" OR IoT OR sensor)
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR Singapore)
```

## Set E: Practical Adoption and Pathways

**E1: Technology adoption barriers in agriculture**

```
TS = ("technology adoption" OR "digital adoption" OR "ICT adoption"
      OR "precision agriculture adoption" OR "AI adoption"
      OR "barrier*" OR "challenge*" OR "obstacle*")
AND TS = (agriculture OR farm* OR "smallholder*" OR "small farm*"
          OR "rural farmer*")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR Myanmar OR "developing countr*")
```

**E2: Service-based and cooperative models** *(early searches only)*

```
TS = ("UAV-as-a-service" OR "drone service*" OR "drone hire"
      OR "IoT cooperative*" OR "shared service*" OR "pay-per-use"
      OR "agricultural service provider*" OR "custom hiring centre"
      OR "precision agriculture service*")
AND TS = (agriculture OR farm* OR rice OR "oil palm" OR sugarcane
          OR "smallholder*")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "developing countr*")
```

**E3: Policy and capacity building for digital agriculture in developing countries**

```
TS = ("digital agriculture polic*" OR "agricultural digital transformation"
      OR "capacity building" OR "farmer training" OR "extension service*"
      OR "digital literacy" OR "e-agriculture" OR "agri-digital")
AND TS = ("Southeast Asia" OR Indonesia OR Vietnam OR Thailand
          OR Malaysia OR Philippines OR "developing countr*"
          OR "low-income countr*" OR ASEAN)
```

**E4: Lessons from other developing regions** *(background only; non-ASEAN results are not added to the database)*

```
TS = ("smallholder*" AND ("digital technology" OR "mobile technology"
      OR "precision agriculture" OR "AI" OR "machine learning"))
AND TS = ("sub-Saharan Africa" OR "South Asia" OR "Latin America"
          OR India OR "East Africa" OR "West Africa")
AND TS = (adoption OR "success factor*" OR "lesson*" OR "scale up"
          OR "transferable" OR "replicabl*")
```
