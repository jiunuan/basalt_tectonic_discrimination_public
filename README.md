# Basalt Tectonic Discrimination via a Dual-Stream ViT–Transformer
## *Partial Release*

> A deep-learning workflow that classifies basalt samples into **9 tectonic settings**
> from 36 major / trace geochemical elements, and extrapolates the trained model to
> **Archean** basalts to probe early-Earth tectonic regimes.

![release](https://img.shields.io/badge/release-partial-yellow)
![python](https://img.shields.io/badge/python-%3E%3D3.10-blue)
![license](https://img.shields.io/badge/license-MIT-green)

---

## About this repository (partial release)

This is a **partial release**. It publishes the data acquisition & preprocessing,
missing-value imputation, standardization / normalization, visualization, methodology
documentation, and the visual workflow designer, together with **de-identified data
samples** that illustrate the field schema. The **core model GeoDAN (dual-stream
ViT + Transformer with explicit missing-value encoding) — its architecture and training
code, the trained weights, the model-coupled SHAP interpretability code, the core
Archean missing-encoded prediction scripts, as well as the full datasets and prediction
results — are not included here.**

The complete code, trained weights, and datasets will be provided separately (the
datasets via Zenodo, with a DOI). If you need to verify the complete code and data
before then, please contact the corresponding author by email.

### Included / Not-yet-included

| Module | Content | Status |
|---|---|---|
| `01_preprocessing/` | GEOROC / PetDB rule-based filtering, merging, train/test split | ✅ included |
| `02_imputation/` | Global random-forest imputation + missing mask | ✅ included |
| `03_normalization/` | Anhydrous major-element standardization + selective SMOTE + quantile-bin normalization | ✅ included |
| `07_figures/` | Data-distribution / geographic figures | ✅ included |
| `config/`, `docs/` | Path configuration, end-to-end methodology docs | ✅ included |
| `tools/geochem_workflow_designer/` | Visual workflow designer (example workflows removed) | ✅ included |
| `data/samples/` | De-identified data samples (insufficient to train / reproduce) | ✅ included |
| `04_model/` | **GeoDAN dual-stream architecture + training + ablations / baselines + 5-fold CV** | ⛔ not included |
| `05_interpretation/` | **SHAP interpretability (Figure 7, model-coupled)** | ⛔ not included |
| `06_archean_application/` (core prediction scripts) | **Archean missing-encoded prediction + candidate-pool construction + Figure 9 + domain-shift diagnostics** | ⛔ not included |
| Model weights `*.pth`, full data, prediction tables | — | ⛔ not included (data via Zenodo) |

---

## 1. Method overview

Main model **GeoDAN = dual-stream ViT + Sequence Transformer (explicit missing-value encoding)**:

- **Matrix branch (ViT):** the 36 elements are arranged into a **6×6 matrix** with two
  channels (quantile-binned values + original missing mask) → Patch Embedding → ViT Encoder;
- **Sequence branch (Transformer):** the 36 elements form a sequence in a fixed geochemical
  order, each carrying two features (value + missing mask) → Linear Embedding → Transformer Encoder;
- **Fusion:** mean-pooling of both branches → concatenation → MLP classification head → 9 tectonic settings;
- **Loss:** plain cross-entropy (no class weighting); class imbalance is handled by selective
  SMOTE on the training set only.

> The model **implementation code** is not included in this repository (see `04_model/README.md`);
> the description above matches the paper's methods.

**9 tectonic settings:** `SPREADING_CENTER`, `OCEAN_ISLAND`, `CONTINENTAL_RIFT`, `OCEANIC_PLATEAU`,
`CONTINENTAL_FLOOD_BASALT`, `BACK-ARC_BASIN`, `Island_arc`, `Continental_arc`, `Intra-oceanic_arc`.

---

## 2. Pipeline overview

```mermaid
flowchart LR
    A["Raw data<br/>GEOROC · PetDB 2.0"] --> B["Rule-based filtering + merge<br/>(FeOT unification · drop Archean)"]
    B --> C["Train/test split"]
    C --> D["Global RF imputation<br/>+ missing mask"]
    D --> E["Anhydrous major-element standardization<br/>→ selective SMOTE (train only)<br/>→ quantile-bin normalization"]
    E --> F["Train GeoDAN dual-stream<br/>(⛔ not included)"]
    F --> G["SHAP interpretability<br/>(⛔ not included)"]
    F --> H["Archean missing-encoded prediction<br/>(⛔ core scripts not included)"]
```

> For full steps with per-step inputs/outputs and script mapping, see **[docs/workflow.md](docs/workflow.md)**
> (steps that are not yet included are flagged there).

---

## 3. Environment & installation

Python **≥ 3.10** is recommended.

```bash
git clone <repository-url>
cd basalt_tectonic_discrimination_public

conda create -n basalt python=3.10 -y
conda activate basalt
pip install -r requirements.txt
```

> **PyTorch:** `torch` in `requirements.txt` is a placeholder; install the build matching
> your local CUDA from [pytorch.org](https://pytorch.org).

---

## 4. Runnable (included) parts

All stage scripts take **no command-line arguments**; configuration lives at the top of each
script and in `config/paths.py`:

```bash
# (1) Preprocessing (the GUIs are optional tuning tools)
python 01_preprocessing/filter/extract_georoc.py
python 01_preprocessing/filter/extract_petdb.py
python 01_preprocessing/combine_list.py
python 01_preprocessing/split_train_test.py

# (2) Global imputation + missing mask
python 02_imputation/imputation_train_predict.py

# (3) Standardization / SMOTE / normalization
python 03_normalization/normalize_major_elements.py
python 03_normalization/selective_smote.py
python 03_normalization/normalize.py

# (4) Data-distribution figures
python 07_figures/selected_element_boxplots.py
python 07_figures/distribution_elevation.py   # optional: requires a world basemap
```

> These steps require the full data. `data/samples/` contains only de-identified samples for
> inspecting the field schema and is **not sufficient** to actually run or reproduce results.

**Leakage-prevention convention:** the train/test split happens at the split step; afterwards
the global imputer, SMOTE, and quantile boundaries are **fit on the training set only**
(quantiles are fit on the pre-SMOTE training set), while the test set and the Archean set are
only transformed. The Archean set is not imputed — missing values are encoded explicitly as
"value 0 + mask 1".

---

## 5. Data availability

See **[data/README.md](data/README.md)**. This repository ships de-identified samples under
`data/samples/`; the full datasets (modern merged table, Archean candidate pool, GeoDAN
prediction results) will be released via Zenodo with a DOI.

---

## 6. Visual workflow designer (tools/geochem_workflow_designer)

A drag-and-drop tool to orchestrate and visualize the data-processing pipeline
(Python backend + Vue frontend). This release **does not include the example workflow
definitions** (they reference the core model chain and local paths); the designer itself works:

```bash
cd tools/geochem_workflow_designer
pip install -r requirements.txt
npm install
python app.py                 # start backend API + Vue frontend
# backend only: python app.py --backend-only
```

---

## 7. Citation

Full citation information (paper and Zenodo dataset, with DOIs) will be added upon the
official release.

## 8. License / Acknowledgements / Contact

- **License:** [MIT License](LICENSE) (please complete the author information in `LICENSE`).
- **Acknowledgements:** the GEOROC and PetDB databases and their data contributors;
  the Archean dataset of Liu et al. (2024).
- **Contact:** `<corresponding-author email placeholder>`
