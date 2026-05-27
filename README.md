# Machine Learning and AI in Life Sciences Projects

This repository contains a set of course projects from *PraxisS: Machine Learning and AI in Life Sciences*.

The projects cover metabolomics classification, missing/dirty data experiments, cancer classification from RNA profiles, 3D reconstruction, and graph neural networks for molecular property prediction. Each project is kept in its own folder with the notebooks, scripts, and data used for that specific task.

## Project Overview

| Project | Topic | Main Work |
|---|---|---|
| `PROJECT_1` | Metabolomics classification | Preprocesses the MTBLS92 metabolomics dataset and trains baseline classifiers. |
| `PROJECT_2` | Dirty data and imputation | Simulates changed and missing values, applies cleaning strategies, and compares model performance. |
| `PROJECT_3` | Cancer classification from RNA profiles | Uses tumor-educated platelet expression data for binary and multiclass cancer classification. |
| `PROJECT_4` | Non-rigid structure from motion | Reconstructs 3D structure from 2D point tracks using geodesic/depth-based optimization. |
| `PROJECT_5` | 2D/3D registration | Implements sightline calculation and shape-from-template style 3D reconstruction. |
| `PROJECT_7` | Geometric deep learning | Builds graph neural network components on molecular graph data. |
| `PROJECT_8` | Hyperbolic graph neural networks | Extends graph learning with hyperbolic embeddings and graph convolution. |
| `PROJECT_9` | Equivariant graph neural networks | Implements invariant/equivariant graph layers for molecular property prediction. |

## Repository Structure

```text
.
├── PROJECT_1/
│   ├── data/
│   └── src/
│       ├── 01_data_preprocessing.ipynb
│       └── 02_classification_analysis.ipynb
├── PROJECT_2/
│   ├── data/
│   └── src/
│       ├── 01_data_dirtying.ipynb
│       └── 02_analysis.ipynb
├── PROJECT_3/
│   ├── data/
│   └── src/
│       └── analysis.ipynb
├── PROJECT_4/
│   ├── data/
│   ├── output/
│   └── src/
│       ├── main.py
│       └── nrsfm_geodesics_depths.py
├── PROJECT_5/
│   └── src/
├── PROJECT_7/
│   └── src/
├── PROJECT_8/
│   └── src/
└── PROJECT_9/
    └── src/
```

## Project Notes

### `PROJECT_1`: Metabolomics Classification

This project works with the MTBLS92 metabolomics dataset. The first notebook performs preprocessing, and the second notebook trains and evaluates classification models.

Main files:

- `PROJECT_1/src/01_data_preprocessing.ipynb`
- `PROJECT_1/src/02_classification_analysis.ipynb`

### `PROJECT_2`: Dirty Data and Imputation

This project creates different versions of the MTBLS92 dataset with changed or removed values. It compares how classification performance changes after different cleaning and imputation strategies.

Main files:

- `PROJECT_2/src/01_data_dirtying.ipynb`
- `PROJECT_2/src/02_analysis.ipynb`

### `PROJECT_3`: Cancer Classification from RNA Profiles

This project uses gene-expression data from tumor-educated platelets. It includes preprocessing, label encoding, class-balance checks, binary classification, multiclass classification, and model evaluation.

Main file:

- `PROJECT_3/src/analysis.ipynb`

### `PROJECT_4`: Non-rigid Structure from Motion

This project reconstructs 3D structure from 2D point trajectories. The implementation estimates sightlines, depths, and 3D point structure using a geodesic/depth optimization approach.

Main files:

- `PROJECT_4/src/main.py`
- `PROJECT_4/src/nrsfm_geodesics_depths.py`

### `PROJECT_5`: 2D/3D Registration

This project implements components for template-based 3D reconstruction, including sightline calculation and constrained depth estimation.

Main files:

- `PROJECT_5/src/2D_3D_registration.py`
- `PROJECT_5/src/calculate_sightlines.py`
- `PROJECT_5/src/optimization.py`

### `PROJECT_7`: Geometric Deep Learning

This notebook builds graph neural network components using molecular graph data and applies them to property prediction on QM9-style inputs.

Main file:

- `PROJECT_7/src/GeometricDeepLearning.ipynb`

### `PROJECT_8`: Hyperbolic Graph Neural Networks

This notebook explores hyperbolic embeddings and graph convolution for molecular graph learning.

Main file:

- `PROJECT_8/src/HyperbolicGNN.ipynb`

### `PROJECT_9`: Equivariant Graph Neural Networks

This notebook implements invariant and equivariant graph layers for molecular structures, with a focus on using atom positions in graph neural network models.

Main file:

- `PROJECT_9/src/EquivariantGNN.ipynb`

## Notes

- Projects are organized as separate assignments rather than one continuous pipeline.
- Some notebooks include saved outputs from the original runs.
- Data files are included where they were part of the project submission.
- `src/` is used consistently for source notebooks and scripts.
