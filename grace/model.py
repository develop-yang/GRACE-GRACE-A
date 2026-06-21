"""Core GRACE algorithm: full O(n^2) version and anchor-accelerated GRACE-A."""

import numpy as np
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.cluster import SpectralClustering, KMeans
from scipy.spatial.distance import cdist

from .utils import otsu_threshold, compute_req, count_components


# ============================================================================
# Embedding Construction
# ============================================================================

def compute_statistical_embedding(features):
    oh = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
    onehot = oh.fit_transform(features)
    scaled = StandardScaler().fit_transform(onehot)
    norms = np.linalg.norm(scaled, axis=1, keepdims=True)
    return scaled / (norms + 1e-8)


def compute_semantic_embedding(features, feature_names, descriptions, encoder):
    n, m = features.shape
    d_e = encoder.embedding_dim

    keys = set()
    for i in range(n):
        for j in range(m):
            fname = feature_names[j] if j < len(feature_names) else f"attr_{j}"
            keys.add(f"{fname}_{features[i, j]}")

    key_to_emb = {}
    for key in keys:
        if key not in descriptions:
            raise ValueError(f"Missing description for key: {key}")
        key_to_emb[key] = encoder.encode(descriptions[key])

    # Assemble per-sample embeddings
    emb = np.zeros((n, m, d_e), dtype=np.float32)
    for i in range(n):
        for j in range(m):
            fname = feature_names[j] if j < len(feature_names) else f"attr_{j}"
            emb[i, j, :] = key_to_emb[f"{fname}_{features[i, j]}"]

    sample_emb = emb.reshape(n, -1)
    scaled = StandardScaler().fit_transform(sample_emb)
    norms = np.linalg.norm(scaled, axis=1, keepdims=True)
    return scaled / (norms + 1e-8)


# ============================================================================
# Natural Neighbor Graph
# ============================================================================

def _build_natural_neighbor_graph(sim_matrix):
    n = sim_matrix.shape[0]
    max_k = min(n - 1, int(np.sqrt(n) * 3))
    nn = None
    for k in range(1, max_k + 1):
        knn = np.zeros((n, n), dtype=bool)
        for i in range(n):
            sims = sim_matrix[i].copy()
            sims[i] = -np.inf
            top_k = np.argsort(sims)[-k:]
            knn[i, top_k] = True
        nn = knn & knn.T
        if np.all(np.sum(nn, axis=1) >= 1):
            return nn.astype(float)
    return nn.astype(float) if nn is not None else np.zeros((n, n))


# ============================================================================
# Dual-View Neighborhood Consistency
# ============================================================================

def apply_dvnc(stat_emb, sem_emb, n_clusters):

    n = len(stat_emb)
    sim_stat = stat_emb @ stat_emb.T
    sim_sem = sem_emb @ sem_emb.T

    nn_stat = _build_natural_neighbor_graph(sim_stat)
    nn_sem = _build_natural_neighbor_graph(sim_sem)
    gamma = nn_stat * nn_sem

    upper = gamma[np.triu_indices(n, k=1)]
    nonzero = upper[upper > 0]
    if len(nonzero) == 0:
        return np.clip(sim_sem, 0, 1)

    tau_c = otsu_threshold(nonzero)
    discount = 1 - tau_c
    refined = sim_sem.copy()

    for i in range(n):
        for j in range(i + 1, n):
            c = gamma[i, j]
            if c > tau_c:
                alpha = 1.0 + c                 # strong enhancement
            elif c > 0:
                alpha = 1.0 + c * discount      # discounted enhancement
            else:
                alpha = 1.0                      # unchanged
            refined[i, j] *= alpha
            refined[j, i] *= alpha

    return np.clip(refined, 0, 1)


# ============================================================================
# Eigengap-Guided Graph Sparsification
# ============================================================================

def select_threshold_req(sim_matrix, n_clusters):

    n = sim_matrix.shape[0]
    sims = sim_matrix[np.triu_indices(n, k=1)]
    th_min, th_max = np.percentile(sims, 2), np.percentile(sims, 98)
    n_cand = max(20, int(np.sqrt(n)) * 2)
    candidates = []
    for th in np.linspace(th_min, th_max, n_cand):
        adj = (sim_matrix > th).astype(float)
        np.fill_diagonal(adj, 1)
        if (adj.sum() - n) / 2 < n_clusters:
            continue
        n_comp = count_components(adj)
        adj_nd = adj.copy()
        np.fill_diagonal(adj_nd, 0)
        req = compute_req(adj_nd, n_clusters)
        candidates.append((th, n_comp, req))
    if not candidates:
        return (th_min + th_max) / 2
    candidates.sort(key=lambda x: (x[1], -x[2]))
    return candidates[0][0]


# ============================================================================
# Spectral Clustering
# ============================================================================

def _spectral_cluster(sim_matrix, threshold, n_clusters, random_state=42):
    """Apply spectral clustering on the thresholded similarity graph."""
    n = sim_matrix.shape[0]
    adj = (sim_matrix > threshold).astype(float)
    np.fill_diagonal(adj, 1)
    if (adj.sum() - n) / 2 < n_clusters:
        adj = sim_matrix.copy()
        np.fill_diagonal(adj, 1)
    sc = SpectralClustering(
        n_clusters=n_clusters, affinity="precomputed",
        assign_labels="kmeans", random_state=random_state, n_init=10,
    )
    return sc.fit_predict(adj)


# ============================================================================
# GRACE: Full Pipeline  O(n^2)
# ============================================================================

def run_grace(features, feature_names, descriptions, encoder,
              n_clusters, random_state=42):

    stat_emb = compute_statistical_embedding(features)
    sem_emb = compute_semantic_embedding(features, feature_names,
                                         descriptions, encoder)
    refined = apply_dvnc(stat_emb, sem_emb, n_clusters)
    threshold = select_threshold_req(refined, n_clusters)
    return _spectral_cluster(refined, threshold, n_clusters, random_state)


# ============================================================================
# GRACE-A: Anchor-Accelerated Variant  O(n * p)
# ============================================================================

def _select_anchors(embeddings, n_anchors, seed=42):
    """Select anchor points via farthest-point sampling."""
    np.random.seed(seed)
    n = len(embeddings)
    indices = [np.random.randint(n)]
    for _ in range(n_anchors - 1):
        dists = np.min(cdist(embeddings, embeddings[indices]), axis=1)
        probs = dists ** 2
        probs[indices] = 0
        probs /= probs.sum() + 1e-10
        indices.append(np.random.choice(n, p=probs))
    return np.array(indices)


def _apply_dvnc_anchor(stat_emb, sem_emb, anchor_idx, n_clusters):
    """DVNC on the anchor-to-anchor sub-matrix (p x p)."""
    m = len(anchor_idx)
    a_stat = stat_emb[anchor_idx]
    a_sem = sem_emb[anchor_idx]
    sim_stat = a_stat @ a_stat.T
    sim_sem = a_sem @ a_sem.T

    k_lo = max(2, n_clusters // 2)
    k_hi = min(int(np.sqrt(m)), 2 * n_clusters)
    k_hi = max(k_lo + 1, k_hi)
    k_vals = sorted(set([k_lo, (k_lo + k_hi) // 2, k_hi]))
    if not k_vals or max(k_vals) >= m:
        k_vals = [min(5, m - 1)]

    consistency = np.zeros((m, m))
    for k in k_vals:
        for view_sim in [sim_stat, sim_sem]:
            knn = np.zeros((m, m))
            for i in range(m):
                s = view_sim[i].copy()
                s[i] = -np.inf
                knn[i, np.argsort(s)[-k:]] = 1
            knn = np.maximum(knn, knn.T)
            if view_sim is sim_stat:
                knn_stat = knn.copy()
            else:
                knn_sem = knn.copy()
        consistency += knn_stat * knn_sem
    consistency /= len(k_vals)

    upper = consistency[np.triu_indices(m, k=1)]
    nonzero = upper[upper > 0]
    if len(nonzero) == 0:
        return np.clip(sim_sem, 0, 1)

    tau_c = otsu_threshold(nonzero)
    discount = 1 - tau_c
    refined = sim_sem.copy()
    for i in range(m):
        for j in range(i + 1, m):
            c = consistency[i, j]
            if c > tau_c:
                alpha = 1 + c
            elif c > 0:
                alpha = 1 + c * discount
            else:
                alpha = 1
            refined[i, j] *= alpha
            refined[j, i] *= alpha
    return np.clip(refined, 0, 1)


def _anchor_spectral_clustering(sem_emb, anchor_idx, anchor_sim,
                                n_clusters, threshold, seed=42):
    """Spectral clustering via Nystrom approximation on anchors."""
    n = len(sem_emb)
    anchor_emb = sem_emb[anchor_idx]

    dists = cdist(sem_emb, anchor_emb)
    sigma = np.median(dists) + 1e-8
    Z = np.exp(-dists ** 2 / (2 * sigma ** 2))

    adj = (anchor_sim > threshold).astype(float)
    weights = np.sum(adj, axis=1)
    weights = weights / (weights.sum() + 1e-8)
    Z = Z * (1 + weights)
    Z = Z / (Z.sum(axis=1, keepdims=True) + 1e-8)

    try:
        from scipy.sparse.linalg import svds
        k = min(n_clusters + 1, len(anchor_idx) - 1)
        U, S, _ = svds(Z.astype(np.float64), k=k)
        idx = np.argsort(S)[::-1]
        U, S = U[:, idx], S[idx]
    except Exception:
        U, S, _ = np.linalg.svd(Z, full_matrices=False)
        U, S = U[:, :n_clusters + 1], S[:n_clusters + 1]

    emb = U * S
    emb = emb / (np.linalg.norm(emb, axis=1, keepdims=True) + 1e-8)
    return KMeans(n_clusters=n_clusters, random_state=seed,
                  n_init=10).fit_predict(emb)


def run_grace_a(features, feature_names, descriptions, encoder,
                n_clusters, random_state=42):

    n = len(features)
    n_anchors = min(n - 1, 300, max(50, int(np.sqrt(n) * 1.5)))

    stat_emb = compute_statistical_embedding(features)
    sem_emb = compute_semantic_embedding(features, feature_names,
                                         descriptions, encoder)
    anchor_idx = _select_anchors(sem_emb, n_anchors, random_state)
    anchor_sim = _apply_dvnc_anchor(stat_emb, sem_emb, anchor_idx,
                                     n_clusters)
    threshold = select_threshold_req(anchor_sim, n_clusters)
    return _anchor_spectral_clustering(sem_emb, anchor_idx, anchor_sim,
                                       n_clusters, threshold, random_state)
