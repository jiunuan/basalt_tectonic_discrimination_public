# workflows — example workflows (not included)

The example workflow definitions (`.json`) of the visual workflow designer are **not included**
in this release, for two reasons:

1. Some example workflows reference the core GeoDAN training / prediction scripts (`04_model`, etc.),
   which are not included;
2. The file paths in the example workflows are the author's local absolute paths, which are not
   meaningful to publish and may expose private information.

The designer itself (backend `geochem_workflow/` + frontend `frontend/`) is included, and you can
build your own workflows for the included stages (preprocessing / imputation / normalization /
plotting) using your local paths in the UI.

The full example workflows (including the model-training chain) will be provided separately with
the full version.
