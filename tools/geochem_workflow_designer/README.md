# Geochem Workflow Designer

A standalone visual "operator orchestration layer" for the basalt geochemistry processing
pipeline. Its goal is not to replace the research scripts in the main repository, but to organize
the steps into a draggable, savable, and re-runnable node-based workflow.

## What it can do

- Build the preprocessing and modeling pipeline by dragging nodes
- Save / load workflows as JSON
- Execute nodes in DAG order and view logs in the UI
- Built-in executable operators:
  - `Stratified split`
  - `IQR outlier removal`
  - `Anhydrous normalization`
  - `Quantile fit`
  - `Quantile apply`
- Built-in advanced operators that depend on the external environment:
  - `MissForest fit + apply`
  - `SMOTE oversampling`
- A `Script bridge` node to call existing scripts in your project (e.g. GEOROC / PetDB
  preprocessing, dataset merging, model training)

## Directory structure

```text
geochem_workflow_designer/
├─ app.py
├─ README.md
├─ requirements.txt
├─ workflows/            # example workflows are not included in this release
├─ frontend/
└─ geochem_workflow/
   ├─ catalog.py
   ├─ executor.py
   ├─ operations.py
   ├─ presets.py
   ├─ server.py
   ├─ settings.py
   └─ static/
```

## How to run

From the tool directory:

```bash
pip install -r requirements.txt
npm install
python app.py          # start backend API + Vue frontend
# backend only: python app.py --backend-only
```

Then open the local address printed in the console.

## Dependencies

Basic operation only needs:

- `numpy`
- `pandas`

To run the built-in `MissForest` and `SMOTE` nodes you also need:

- `scipy`
- `scikit-learn`
- `imbalanced-learn`

## Scope of this version

- The frontend is plain HTML/CSS/JS (no heavy framework such as React Flow), so it is lightweight
  but closer to a research-workflow MVP.
- The `Script bridge` node calls existing scripts directly; if a script still uses hard-coded
  paths, keep the upstream/downstream paths consistent in the node parameters.
- The built-in `SMOTE` node outputs mainly `feature columns + label column`; metadata columns that
  cannot be naturally inherited by synthetic samples are left blank.

## Possible future extensions

1. Turn `GEOROC/PetDB preprocessing` into proper standard operators rather than script bridges.
2. Add "port semantics" so an upstream output path is passed automatically to downstream nodes.
3. Add workflow version management and run snapshots.
4. Add "run selected node and its downstream only".
5. Add a training-parameter panel and inline result-figure display.
