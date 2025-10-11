---
title: "ZeroDoseMRI"
summary: "Cancer Diagnostics with Synthetic Contrast Enhancement"
status: "ongoing"
start_date: "2024-09-01"
weight: 40                # LAVERE = høyere opp i lista
funding: [""]
partners: ["Helse Møre og Romsdal", "NTNU", "Stanford"]
tags: ["Generative AI", "MRI", "Brain Metastasis"]
---

ZeroDoseMRI is an early-stage research program aiming to replace or substantially reduce gadolinium-based contrast agents in neuro-oncologic MRI by generating high-fidelity synthetic post-contrast images from non-contrast inputs (T1W, FLAIR, DWI) using advanced generative AI. 

A pilot study has established feasibility with a Pix2Pix-based pipeline trained on paired pre/post-contrast data (150 Stanford + 150 UCSF brain-metastasis cases), producing realistic synthetic T1-weighted post-contrast images on held-out patients. 

Building on this proof-of-concept, the project will benchmark GANs against diffusion models, apply robust preprocessing and domain-adaptation strategies, and evaluate image fidelity (SSIM, PSNR, LPIPS, FID) alongside blinded radiologist reader studies focused on lesion conspicuity and diagnostic utility. 

Generalizability will be tested across vendors, scanners, and institutions using a large Stanford cohort (~675 patients) and public UCSF datasets (BMSR n=412; PDGM n=501), spanning distinct tumor phenotypes. 

Prospective clinical validation is planned within routine workflows at Helse Møre og Romsdal (Ålesund Hospital and Sjukehuset Nordmøre og Romsdal, Philips 3T MR 7700), with a power-justified sample of ~100–120 patients and outcomes analyzed using paired diagnostic metrics and reader agreement statistics. 

The initiative leverages AIMI’s infrastructure (HUNT Cloud) and collaborations with NTNU, Stanford, and local clinical leadership to enable secure data handling, GPU-accelerated training, and translational deployment paths. 

If successful, ZeroDoseMRI could offer a safer, more sustainable alternative to GBCA-enhanced imaging, streamline radiology workflows, and expand access for patients contraindicated for contrast. 

Funding is pending, with project start planned for early 2026.
