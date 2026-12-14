# K-Means Clustering from Scratch

[![CI](https://github.com/YOUR_USERNAME/kmeans-clustering/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_USERNAME/kmeans-clustering/actions)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

🇮🇷 [نسخه فارسی](README.fa.md)

A clean NumPy implementation of the **K-Means** clustering algorithm with **k-means++** initialization, applied to the Iris dataset and validated against scikit-learn.

## Features

- K-Means from scratch (assignment/update steps, convergence tolerance, empty-cluster handling)
- k-means++ initialization and multi-restart (`best_of_n`)
- Choosing *k* with the **Elbow method** and **Silhouette score**
- Comparison with `sklearn.cluster.KMeans`
- Evaluation: Inertia, Silhouette, Adjusted Rand Index (ARI)
- PCA visualizations
- Unit tests (pytest) and GitHub Actions CI

## Project structure

```
kmeans-clustering/
├── kmeans_scratch/
│   ├── __init__.py
│   └── model.py          # KMeansScratch, best_of_n
├── tests/
│   └── test_kmeans.py
├── results/              # generated plots and metrics
├── main.py               # full experiment
├── requirements.txt
└── .github/workflows/ci.yml
```

## Quick start

```bash
git clone https://github.com/YOUR_USERNAME/kmeans-clustering.git
cd kmeans-clustering
pip install -r requirements.txt
python main.py
pytest
```

### Use the model on your own data

```python
from kmeans_scratch import KMeansScratch

model = KMeansScratch(n_clusters=3, random_state=42).fit(X)
print(model.labels_, model.centroids_, model.inertia_)
new_labels = model.predict(X_new)
```

## How it works

1. Initialize *k* centroids using k-means++.
2. **Assign** each point to its nearest centroid.
3. **Update** each centroid to the mean of its assigned points.
4. Repeat until the centroids stop moving (shift < `tol`) or `max_iter` is reached.

The objective being minimized is the within-cluster sum of squares:

```
J = Σ_k Σ_{x ∈ C_k} ‖x − μ_k‖²
```

## Results

| Model | Inertia | Silhouette | ARI |
|---|---|---|---|
| From scratch | 139.82 | 0.460 | 0.620 |
| scikit-learn | 139.82 | 0.460 | 0.620 |

The from-scratch implementation matches scikit-learn exactly.

![Clusters](results/clusters_pca.png)
![Elbow and Silhouette](results/elbow_silhouette.png)
![Convergence](results/convergence.png)

**Takeaways**

- Silhouette peaks at k=2 because *versicolor* and *virginica* overlap; k=3 (the true number of species) cleanly isolates *setosa*.
- ARI of 0.62 at k=3 reflects that overlap: K-Means finds roughly spherical groups, not exact species boundaries.

## Limitations of K-Means

- *k* must be chosen in advance
- Sensitive to initialization and outliers
- Assumes roughly spherical, similar-sized clusters
- Features must be scaled

## License

MIT
