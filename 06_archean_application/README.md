# 06_archean_application — Archean application

This directory contains the scripts for the Archean basalt application. The **core prediction
scripts coupled to the GeoDAN model** are not included (provided separately with the full version);
the **downstream construction / analysis / plotting scripts that do not depend on the model** are
included.

## Included (do not load the model)

| Script | Purpose |
|---|---|
| `archean_s3_preprocess.py` | Archean data preprocessing (field alignment / cleaning) |
| `standardize_craton_names.py` | Deterministic offline standardization; geographic names were standardized and manually verified |
| `archean_case_studies_map_ridgeline.py` | 6-craton composition heatmap + high-arc-signal age ridgeline; reads the included compact case-study tables |
| `pca_distribution_consistency.py` | PCA distribution consistency: modern training set vs. Archean application set |
| `training_application_distribution_consistency.py` | Distribution-consistency diagnostics on majors / discrimination ratios |

> The case-study heatmap/ridgeline can be reproduced from the compact derived tables under
> `data/archean/outputs/archean_case_studies/predictions/`. PCA and full
> training-application diagnostics still require the full modern/Archean data release.

## Not included (load / couple to the GeoDAN model)

The full version will include:

- `archean_vit_transformer_dualstream_predict_analysis.py` — main entry for Archean
  missing-encoded prediction (`run_final_prediction()`, loads the core model weights);
- `extended_archean_pool_analysis.py` — candidate-pool construction that calls GeoDAN for prediction;
- `domain_shift_diagnostics.py` — applicability-domain / domain-shift diagnostics (loads the core model);
- `archean_time_evolution.py`, `archean_time_evolution_sensitivity.py` — Archean time-evolution plot and bin-sensitivity plot
  (import the prediction module above).
