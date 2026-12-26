# Technology domains

Task: assign technology domains to agricultural-AI studies.
Allowed domain labels (a study can have one or several; list every one that applies, separated by "; "):
Remote sensing (satellite, UAV/drone or other remote imagery as the main data source); ML / DL (machine learning or deep learning is used as a method); IoT / proximal sensing (IoT, wireless sensor networks, field or handheld sensors, spectrometers, cameras close to the crop or animal); Robotics / automation (robots, autonomous or mechanised machines, automated actuators); Phenotyping (plant trait or phenotype measurement); Adoption / enabling conditions (farmer adoption, perception, policy, readiness or other socio-economic study of these technologies); Other digital agriculture (use ONLY when none of the others fit, e.g. digital platforms, apps, GIS, data systems, models).
First read the 30 labelled examples in "examples" to learn how labels were applied, then classify every item in "to_classify" using only its title and abstract. Do not guess from outside knowledge of the paper.
Input: domain_task.json in the same folder. Output: a JSON object {id: "label; label"} written to the output path given. Reply only with the count done.
