"""Run the full K-Means experiment on the Iris dataset."""

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans as SkKMeans
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.preprocessing import StandardScaler

from kmeans_scratch import best_of_n

OUT_DIR = "results"
SEED = 42
K = 3


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    # 1) Data
    iris = load_iris()
    X_raw, y_true = iris.data, iris.target
    X = StandardScaler().fit_transform(X_raw)
    pca = PCA(n_components=2, random_state=SEED).fit(X)
    X_pca = pca.transform(X)

    # 2) Choose k: elbow + silhouette
    ks = list(range(2, 11))
    inertias, sils = [], []
    for k in ks:
        m = best_of_n(X, k)
        inertias.append(m.inertia_)
        sils.append(silhouette_score(X, m.labels_))
    best_k = ks[int(np.argmax(sils))]
    print(f"Best k by silhouette: {best_k}")

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    ax[0].plot(ks, inertias, "o-", color="#2a6fdb")
    ax[0].set(title="Elbow Method", xlabel="k", ylabel="Inertia (WCSS)")
    ax[1].plot(ks, sils, "s-", color="#e0572b")
    ax[1].axvline(best_k, ls="--", color="gray")
    ax[1].set(title="Silhouette Score", xlabel="k", ylabel="Score")
    for a in ax:
        a.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/elbow_silhouette.png", dpi=150)
    plt.close()

    # 3) Final model + comparison with scikit-learn
    scratch = best_of_n(X, K)
    sk = SkKMeans(n_clusters=K, init="k-means++", n_init=10, random_state=SEED).fit(X)

    results = pd.DataFrame(
        {
            "Model": ["From scratch", "scikit-learn"],
            "Inertia": [scratch.inertia_, sk.inertia_],
            "Silhouette": [silhouette_score(X, scratch.labels_), silhouette_score(X, sk.labels_)],
            "ARI": [adjusted_rand_score(y_true, scratch.labels_), adjusted_rand_score(y_true, sk.labels_)],
        }
    ).round(4)
    print(results.to_string(index=False))
    results.to_csv(f"{OUT_DIR}/metrics.csv", index=False)

    # 4) Plots
    centers_2d = pca.transform(scratch.centroids_)
    fig, ax = plt.subplots(1, 2, figsize=(12, 5))
    ax[0].scatter(X_pca[:, 0], X_pca[:, 1], c=y_true, cmap="viridis", s=35, edgecolor="k", lw=0.3)
    ax[0].set_title("True species")
    ax[1].scatter(X_pca[:, 0], X_pca[:, 1], c=scratch.labels_, cmap="viridis", s=35, edgecolor="k", lw=0.3)
    ax[1].scatter(centers_2d[:, 0], centers_2d[:, 1], c="red", marker="X", s=250, edgecolor="k", label="Centroids")
    ax[1].set_title(f"K-Means clusters (k={K})")
    ax[1].legend()
    for a in ax:
        a.set(xlabel="PC1", ylabel="PC2")
        a.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/clusters_pca.png", dpi=150)
    plt.close()

    plt.figure(figsize=(6, 4))
    plt.plot(range(1, len(scratch.history_) + 1), scratch.history_, "o-")
    plt.title("Convergence (from scratch)")
    plt.xlabel("Iteration")
    plt.ylabel("Inertia")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/convergence.png", dpi=150)
    plt.close()

    df = pd.DataFrame(X_raw, columns=iris.feature_names)
    df["cluster"] = scratch.labels_
    profile = df.groupby("cluster").mean().round(2)
    profile["size"] = df.groupby("cluster").size()
    profile.to_csv(f"{OUT_DIR}/cluster_profile.csv")
    print(f"Converged in {scratch.n_iter_} iterations. Outputs saved in '{OUT_DIR}/'.")


if __name__ == "__main__":
    main()
