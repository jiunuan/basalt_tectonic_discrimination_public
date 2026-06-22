# 05_interpretation — SHAP interpretability (not included)

> **The code in this directory is tightly coupled to the model (it depends on the core GeoDAN
> structure and weights) and is not included in this partial release; it will be provided
> separately with the full version.**

This stage is the model interpretability analysis (paper Figure 7): using SHAP to compute global
and per-class importance and directionality over the 36 geochemical features of the GeoDAN
dual-stream model. Because it directly reuses the core model structure and data-loading interface,
it is kept together with the core model.

The full version will include:

- `shap_vit_transformer_dualstream.py` — SHAP computation (reusing the GeoDAN model structure and data loading);
- `plot_shap_figure7_summary.py` — Figure 7 summary plot (true_class_median convention);
- a helper script to re-draw Figure 7 a/c subplots from cache.

For the methodology, see the root `README.md` and `docs/workflow.md`.
