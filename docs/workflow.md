# End-to-end Workflow (partial release)

This document gives the complete sequence from raw data to model training, interpretability,
and the Archean application, with the **script / input / output** mapping for each step. All
path constants are defined centrally in [`config/paths.py`](../config/paths.py); no script
contains hard-coded absolute paths.

> **Note:** steps marked **⛔ (not included)** have their implementation code excluded from this
> partial release (see the `README.md` in the corresponding directory); this document keeps their
> place in the pipeline and the methodological conventions.

> On leakage prevention: the train/test split is made at the very **start** (step 3) by stratified
> sampling; afterwards all fitting operations (the global random-forest imputer, SMOTE, quantile
> boundaries) are **fit on the training set only**, while the test set and the Archean application
> set are only transformed. The quantile boundaries must be fit on the **pre-SMOTE** training set.

## Core methodological conventions (GeoDAN explicit missing-value encoding)

- **Imputation:** modern data are completed by **one global** `StandardScaler` + 36
  `RandomForestRegressor`s (each element predicted from the other 35), all fit on the training
  set; `TECTONIC SETTING` does not participate in fitting. The original missing state **before**
  imputation is saved as a binary mask (1 = originally missing, 0 = originally measured) and fed
  to the model as a second channel.
- **No imputation for Archean:** missing element values are fixed to `0`, and a 36-dim binary
  mask tells the model explicitly where data are missing; the modern random-forest imputer is
  never used.
- **Class imbalance:** on the training set only, five minority classes are oversampled to 3,000
  via plain SMOTE; the loss is plain cross-entropy with **no class weights**. SMOTE-synthesized
  rows have their missing mask set uniformly to 0.
- **Dual-stream input:** the ViT branch arranges the 36 elements into two `6×6` images (value +
  mask); the Transformer branch lets each element carry two features (value + mask).

---

## Step-by-step mapping

| # | Stage | Script | Status |
|---|---|---|---|
| 0 | Convergent-margin subdivision (external, not in this repo) | *(separate project's output CSV, used as the input starting point)* | external |
| 1a | GEOROC rule-based filtering | `01_preprocessing/filter/extract_georoc.py` | ✅ |
| 1b | PetDB rule-based filtering | `01_preprocessing/filter/extract_petdb.py` | ✅ |
| 2 | Merge GEOROC + PetDB | `01_preprocessing/combine_list.py` | ✅ |
| 3 | Train/test split (stratified 0.2, seed=32) | `01_preprocessing/split_train_test.py` | ✅ |
| 4 | Global RF imputation + missing mask | `02_imputation/imputation_train_predict.py` | ✅ |
| 5 | Anhydrous major-element standardization | `03_normalization/normalize_major_elements.py` | ✅ |
| 6 | Selective SMOTE (training set only) | `03_normalization/selective_smote.py` | ✅ |
| 7 | Quantile-bin normalization (fit on pre-SMOTE training set) | `03_normalization/normalize.py` | ✅ |
| 8 | **Training + ablations + baselines (GeoDAN dual-stream)** | `04_model/ablation_v4_vit_transformer.py` | ⛔ not included |
| 8' | **5-fold cross-validation within the training set** | `04_model/kfold_vit_transformer.py` | ⛔ not included |
| 9 | **SHAP interpretability** | `05_interpretation/*` | ⛔ not included |
| 10a | **Archean candidate-pool construction (calls GeoDAN)** | `06_archean_application/extended_archean_pool_analysis.py` | ⛔ not included |
| 10b | Geographic names were standardized and manually verified | `06_archean_application/standardize_craton_names.py` | ✅ |
| 10c | **Archean missing-encoded prediction (main entry)** | `06_archean_application/archean_vit_transformer_dualstream_predict_analysis.py` | ⛔ not included |
| 10d | **Archean time-evolution analysis + bin sensitivity** | `06_archean_application/archean_time_evolution.py`, `archean_time_evolution_sensitivity.py` | ⛔ not included |
| 10e | 6-craton case-study composition + ridgeline | `06_archean_application/archean_case_studies_map_ridgeline.py` | ✅ |
| 10f | **Applicability-domain / domain-shift diagnostics (loads the model)** | `06_archean_application/domain_shift_diagnostics.py` | ⛔ not included |
| 10g | Distribution consistency | `06_archean_application/pca_distribution_consistency.py`, `training_application_distribution_consistency.py` | ✅ |
| 11 | Data-distribution boxplots / global geographic map | `07_figures/selected_element_boxplots.py`, `distribution_elevation.py` | ✅ |

> ✅ = included; ⛔ = not included in this partial release, provided separately with the full version.
> Step 10e runs from the included compact six-case prediction tables. Steps 10b and 10g still
> require the full Archean/modern data release or a complete GeoDAN prediction table.

---

## Key conventions (unified baselines)

- The **final normalized datasets** are `06_normalized/06_normalize_basalt_{train,test}.csv`;
  training, SHAP, and the Archean scripts all read from this baseline.
- The **missing mask** is `05_imputed/03_{train,test}_missing_mask.csv`, recording the original
  missing state **before** imputation; both training and SHAP use it as a second channel.
- **Archean missing encoding:** missing values are encoded as `0` with mask value `1`, normalized
  using only the training-set `quantile_params.json`, independent of any modern imputation model.

---

## Run order (included parts)

```bash
# 1–3 Preprocessing
python 01_preprocessing/filter/extract_georoc.py
python 01_preprocessing/filter/extract_petdb.py
python 01_preprocessing/combine_list.py
python 01_preprocessing/split_train_test.py
# 4 Global imputation + missing mask
python 02_imputation/imputation_train_predict.py
# 5–7 Standardization / SMOTE / normalization
python 03_normalization/normalize_major_elements.py
python 03_normalization/selective_smote.py
python 03_normalization/normalize.py
# 10b Geographic-name standardization (after the prediction table is available)
python 06_archean_application/standardize_craton_names.py
# 10e Six-case composition heatmap + high-arc age ridgeline
python 06_archean_application/archean_case_studies_map_ridgeline.py
# 11 Data-distribution figures
python 07_figures/selected_element_boxplots.py
python 07_figures/distribution_elevation.py   # optional: requires a world basemap

# Code for steps 8/9/10 (training / SHAP / core Archean prediction) is provided separately with the full version.
```
