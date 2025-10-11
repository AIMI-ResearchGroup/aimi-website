---
title: "IMAGINE"
summary: "Improved Diagnostics of Breast Cancer using Artificial Intelligence"
status: "ongoing"
start_date: "2022-09-01"
weight: 30                # LAVERE = høyere opp i lista
funding: [""]
partners: ["Helse Møre og Romsdal", "NTNU", "Akershus University Hospital"]
tags: ["AI", "MRI", "Breast Cancer", "Segmentation"]
---

IMAGINE (Improved Diagnostics of Breast Cancer using Artificial Intelligence) is an ongoing research program (concluding in early 2026) that develops and validates deep-learning methods for dynamic contrast-enhanced breast MRI to improve automation, accuracy, and efficiency in clinical workflows. A comparative study across seven architectures introduced a standardized breast-boundary definition and showed that UNet++ achieved the highest Dice scores, UNet generalized best on validation, and FCN-ResNet50 offered the lowest carbon footprint with competitive performance; boundary analyses (Hausdorff distance) favored UNet/UNet++ and DeepLabv3. 

A second study quantified how breast-region segmentation (BRS) and volume optimization affect downstream breast-lesion segmentation (BLS). On the Stavanger DCE-MRI cohort, moving from no BRS to an optimized-volume BRS increased test Dice from 0.414 to 0.640 and reduced false positives, while cutting training time and estimated carbon footprint roughly 4–5× (≈0.59→0.13 kg CO₂ per fold). 

Together, these results highlight IMAGINE’s dual emphasis on clinically grounded accuracy and sustainability—standardized preprocessing and model selection that improve segmentation quality, enable faster inference/training, and reduce environmental impact—laying the groundwork for robust, scalable decision-support in breast MRI.
