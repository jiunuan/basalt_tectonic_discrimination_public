# 04_model — core model (not included)

> **The code and trained weights in this directory are the core of this study and are not
> included in this partial release; they will be provided separately with the full version.**

This stage contains the core contribution: **GeoDAN — a dual-stream ViT + Sequence Transformer
with explicit missing-value encoding** for basalt tectonic-setting discrimination, together with
its training / ablation / baseline / 5-fold cross-validation code.

The full version will include:

- `ablation_v4_vit_transformer.py` — main-model training + all ablations / comparisons / ML
  baselines (ViT-only, Transformer-only, no-positional-encoding, CNN-BiLSTM, CNN-ViT-Transformer,
  CNN-only, RF / SVM / XGBoost / MLP), with multi-seed mean ± std statistics;
- `kfold_vit_transformer.py` — 5-fold cross-validation within the training set;
- the trained weights `Full_Model_(ViT+Transformer)_best_seed.pth`.

For the **methodological** description (dual-stream structure, explicit missing-encoding
conventions, leakage-prevention flow), see the root `README.md` and `docs/workflow.md`.

For the complete code and weights, please contact the corresponding author by email
(see the root README).
