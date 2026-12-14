import numpy as np
import pytest
from sklearn.datasets import make_blobs
from sklearn.metrics import adjusted_rand_score

from kmeans_scratch import KMeansScratch, best_of_n


@pytest.fixture
def blobs():
    return make_blobs(n_samples=300, centers=3, cluster_std=0.6, random_state=0)


def test_recovers_well_separated_clusters(blobs):
    X, y = blobs
    model = best_of_n(X, 3)
    assert adjusted_rand_score(y, model.labels_) > 0.95


def test_inertia_never_increases(blobs):
    X, _ = blobs
    model = KMeansScratch(3, random_state=1).fit(X)
    h = model.history_
    assert all(h[i + 1] <= h[i] + 1e-9 for i in range(len(h) - 1))


def test_predict_matches_labels(blobs):
    X, _ = blobs
    model = KMeansScratch(3, random_state=1).fit(X)
    assert np.array_equal(model.predict(X), model.labels_)


def test_reproducible_with_seed(blobs):
    X, _ = blobs
    a = KMeansScratch(3, random_state=7).fit(X)
    b = KMeansScratch(3, random_state=7).fit(X)
    assert np.allclose(a.centroids_, b.centroids_)


def test_too_many_clusters_raises():
    with pytest.raises(ValueError):
        KMeansScratch(10).fit(np.zeros((3, 2)))
