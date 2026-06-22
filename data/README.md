# Data (partial release · Data Availability)

> **This repository provides only de-identified samples (`data/samples/`) to illustrate the
> field schema; they are not sufficient to train the model or reproduce the paper's results.
> The full datasets will be released via Zenodo.**

## 1. What is included: de-identified samples

`data/samples/` contains stratified small samples, intended only to show the **field structure
and value ranges**:

| Sample file | Rows | Description | Columns removed for de-identification |
|---|---|---|---|
| `modern_basalt_combined_SAMPLE.csv` | 225 (25 per class × 9) | Modern basalt merged table sample (36 elements + label + age) | coordinates `longitude/latitude/LONGITUDE/LATITUDE` |
| `archean_pool_SAMPLE.csv` | 360 (stratified by craton) | Archean candidate-pool sample (craton + ages + elements) | `REFERENCE`, `SAMPLE_ID`, `LATITUDE`, `LONGITUDE`, `Arc_probability3` (model-prediction column) |

> The samples are a tiny stratified subset (seed=42) and **cannot be used to train or reproduce results**.

## 2. The 36 geochemical feature columns

The model input is 36 major + trace elements (majors in WT%, traces in PPM):

```
NA2O MGO AL2O3 SIO2 P2O5 K2O CAO TIO2 MNO FEOT   (10 major oxides, WT%)
RB V CR CO NI BA SR Y ZR NB LA CE PR ND SM EU GD TB DY HO ER YB LU HF TA TH  (26 traces, PPM)
```

They are arranged two ways: a **6×6 geochemical-affinity matrix** (ViT branch) and a
**36-element sequence ordered by incompatibility** (Transformer branch).

## 3. The 9 tectonic-setting labels (`TECTONIC SETTING`)

`SPREADING_CENTER`, `OCEAN_ISLAND`, `CONTINENTAL_RIFT`, `OCEANIC_PLATEAU`,
`CONTINENTAL_FLOOD_BASALT`, `BACK-ARC_BASIN`, `Island_arc`, `Continental_arc`, `Intra-oceanic_arc`.

## 4. Data sources (raw data publicly available)

| Source | Description |
|---|---|
| **GEOROC** | Geochemistry of continental and oceanic basalts (https://georoc.eu) |
| **PetDB** | Geochemistry of oceanic and seafloor rocks (https://search.earthchem.org/) |
| **Convergent-margin subdivision** | Reclassification of convergent-margin settings (island arc / continental arc / back-arc basin, etc.), with LLM-assisted review, produced by a separate project; its code is not part of this repository |
| **Archean application set** | Global Archean basalt dataset of Liu et al. (2024) + 6 craton case studies |

## 5. Full data (Zenodo)

The full data will be provided as a curated data release on Zenodo (modern merged table,
Archean candidate pool, GeoDAN prediction results), with the DOI and a placement-path table
added to the root `README.md`.
