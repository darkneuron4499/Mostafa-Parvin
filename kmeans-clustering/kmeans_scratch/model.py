"""K-Means implemented from scratch with NumPy (k-means++ initialization)."""

import numpy as np


def _sq_dists(X, centroids):
    """Squared Euclidean distance between every point and every centroid."""
    return ((X[:, None, :] - centroids[None, :, :]) ** 2).sum(axis=2)


class KMeansScratch:
    """K-Means clustering.

    Parameters
    ----------
    n_clusters : int
        Number of clusters (k).
    max_iter : int
        Maximum number of iterations.
    tol : float
        Stop when the centroid shift (Frobenius norm) is below this value.
    random_state : int or None
        Seed for reproducibility.
    """

    def __init__(self, n_clusters=3, max_iter=300, tol=1e-4, random_state=None):
        self.n_clusters = n_clusters
        self.max_iter = max_iter
        self.tol = tol
        self.rng = np.random.default_rng(random_state)

    def _init_centroids(self, X):
        """k-means++: pick far-apart initial centroids."""
        n = X.shape[0]
        centroids = [X[self.rng.integers(n)]]
        for _ in range(1, self.n_clusters):
            d2 = _sq_dists(X, np.array(centroids)).min(axis=1)
            centroids.append(X[self.rng.choice(n, p=d2 / d2.sum())])
        return np.array(centroids)

    def fit(self, X):
        X = np.asarray(X, dtype=float)
        if self.n_clusters > X.shape[0]:
            raise ValueError("n_clusters cannot exceed the number of samples")

        self.centroids_ = self._init_centroids(X)
        self.history_ = []
        for i in range(self.max_iter):
            # Assignment step
            dists = _sq_dists(X, self.centroids_)
            labels = dists.argmin(axis=1)

            # Update step
            new_centroids = self.centroids_.copy()
            for k in range(self.n_clusters):
                members = X[labels == k]
                if len(members) > 0:  # keep old centroid if cluster is empty
                    new_centroids[k] = members.mean(axis=0)

            self.history_.append(dists[np.arange(len(X)), labels].sum())
            shift = np.linalg.norm(new_centroids - self.centroids_)
            self.centroids_ = new_centroids
            if shift < self.tol:
                break

        self.labels_ = labels
        self.inertia_ = self.history_[-1]
        self.n_iter_ = i + 1
        return self

    def predict(self, X):
        return _sq_dists(np.asarray(X, dtype=float), self.centroids_).argmin(axis=1)

    def fit_predict(self, X):
        return self.fit(X).labels_


def best_of_n(X, k, n_init=10, seed=42):
    """Run K-Means n_init times with different seeds; keep the lowest inertia."""
    best = None
    for s in range(n_init):
        model = KMeansScratch(k, random_state=seed + s).fit(X)
        if best is None or model.inertia_ < best.inertia_:
            best = model
    return best
