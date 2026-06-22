# 06_archean_application — Archean application

This directory contains the scripts for the Archean basalt application. The **core prediction
scripts coupled to the GeoDAN model** are not included (provided separately with the full version);
the **downstream construction / analysis / plotting scripts that do not depend on the model** are
included.

## Included (do not load the model)

| Script | Purpose |
|---|---|
| `archean_s3_preprocess.py` | Archean data preprocessing (field alignment / cleaning) |
| `standardize_craton_with_ai.py` | Craton-name standardization (LLM-assisted, requires an API) |
| `archean_case_studies_map_ridgeline.py` | 6-craton case-study composition bars + high-arc-signal age ridgeline (consumes the prediction table) |
| `pca_distribution_consistency.py` | PCA distribution consistency: modern training set vs. Archean application set |
| `training_application_distribution_consistency.py` | Distribution-consistency diagnostics on majors / discrimination ratios |

> The downstream scripts above need to read the GeoDAN prediction table (a core output, not
> included), so they currently cannot run end-to-end; they are provided to illustrate the
> analysis and plotting methodology.

## Not included (load / couple to the GeoDAN model)

The full version will include:

- `archean_vit_transformer_dualstream_predict_analysis.py` — main entry for Archean
  missing-encoded prediction (`run_final_prediction()`, loads the core model weights);
- `extended_archean_pool_analysis.py` — candidate-pool construction that calls GeoDAN for prediction;
- `domain_shift_diagnostics.py` — applicability-domain / domain-shift diagnostics (loads the core model);
- `figure9_redesign.py`, `figure9_sensitivity.py` — Figure 9 main plot and bin-sensitivity plot
  (import the prediction module above).
