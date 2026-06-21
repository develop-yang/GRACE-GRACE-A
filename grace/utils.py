"""Utility functions for GRACE."""

import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.linalg import eigh


def clustering_accuracy(true_labels, pred_labels):
    true_labels = np.array(true_labels)
    pred_labels = np.array(pred_labels)
    n = len(true_labels)
    max_k = max(len(np.unique(true_labels)), len(np.unique(pred_labels)))
    cost = np.zeros((max_k, max_k), dtype=np.int64)
    for i in range(n):
        cost[int(pred_labels[i]), int(true_labels[i])] += 1
    row_ind, col_ind = linear_sum_assignment(-cost)
    return cost[row_ind, col_ind].sum() / n


def otsu_threshold(values):
    values = np.array(values).flatten()
    values = values[~np.isnan(values) & (values > 0)]
    if len(values) < 2:
        return 0.5
    n_bins = min(256, max(10, len(np.unique(values))))
    hist, bin_edges = np.histogram(values, bins=n_bins)
    centers = (bin_edges[:-1] + bin_edges[1:]) / 2
    w1 = np.maximum(np.cumsum(hist).astype(float), 1)
    w2 = np.maximum(np.cumsum(hist[::-1])[::-1].astype(float), 1)
    m1 = np.cumsum(hist * centers) / w1
    m2 = np.cumsum((hist * centers)[::-1])[::-1] / w2
    if len(w1) < 2:
        return 0.5
    var_b = w1[:-1] * w2[1:] * (m1[:-1] - m2[1:]) ** 2
    if len(var_b) == 0 or np.all(np.isnan(var_b)):
        return 0.5
    return np.clip(centers[np.nanargmax(var_b)], 0.1, 0.9)


def compute_req(adj_matrix, n_clusters):
    n = adj_matrix.shape[0]
    degree = np.maximum(np.sum(adj_matrix, axis=1), 1e-10)
    D_inv_sqrt = np.diag(1.0 / np.sqrt(degree))
    L_sym = np.eye(n) - D_inv_sqrt @ adj_matrix @ D_inv_sqrt
    try:
        eigenvalues = np.sort(np.abs(eigh(L_sym, eigvals_only=True)))
        if n_clusters < len(eigenvalues):
            mean_k = np.mean(eigenvalues[:n_clusters])
            return (eigenvalues[n_clusters] - mean_k) / (mean_k + 1e-6)
    except Exception:
        pass
    return 0.0


def count_components(adj):
    n = adj.shape[0]
    visited = np.zeros(n, dtype=bool)
    n_comp = 0
    for start in range(n):
        if visited[start]:
            continue
        queue = [start]
        visited[start] = True
        while queue:
            node = queue.pop(0)
            for nb in np.where(adj[node] > 0)[0]:
                if not visited[nb]:
                    visited[nb] = True
                    queue.append(nb)
        n_comp += 1
    return n_comp
