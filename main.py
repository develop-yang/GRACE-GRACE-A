
import argparse
import time
import numpy as np
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

from grace.encoder import pretrain_encoder, collect_descriptions_for_training
from grace.model import run_grace, run_grace_a
from grace.utils import clustering_accuracy
from data_loader import load_dermatology, load_descriptions


SEEDS = [42, 123, 456, 789, 1024, 2048, 3096, 4096, 5120, 6144]


def main():
    parser = argparse.ArgumentParser(description="GRACE Clustering Demo")
    parser.add_argument("--anchor", action="store_true",
                        help="Use GRACE-A (anchor-accelerated variant)")
    parser.add_argument("--seeds", type=int, default=10,
                        help="Number of random seeds (default: 10)")
    parser.add_argument("--device", type=str, default="cpu",
                        help="Torch device for encoding (cpu or cuda)")
    args = parser.parse_args()

    variant = "GRACE-A" if args.anchor else "GRACE"
    seeds = SEEDS[:args.seeds]
    run_fn = run_grace_a if args.anchor else run_grace

    # Load data
    data = load_dermatology()
    if data is None:
        print("Error: Dermatology dataset not found in data/dermatology/")
        return
    descriptions = load_descriptions(data["dataset_name"])

    # Fine-tune encoder via InfoNCE (Section 3.4)
    print("Fine-tuning encoder via InfoNCE ...")
    all_texts = collect_descriptions_for_training(descriptions)
    encoder = pretrain_encoder(all_texts, device=args.device)

    features = data["features"]
    feature_names = data["feature_names"]
    true_labels = data["true_labels"]
    n_clusters = len(np.unique(true_labels))
    n, m = features.shape

    print("=" * 60)
    print(f"  {variant} — Dermatology (n={n}, m={m}, K={n_clusters})")
    print("=" * 60)

    ari_list, nmi_list, acc_list = [], [], []
    t0 = time.time()
    for seed in seeds:
        pred = run_fn(features, feature_names, descriptions, encoder,
                      n_clusters, random_state=seed)
        ari_list.append(adjusted_rand_score(true_labels, pred))
        nmi_list.append(normalized_mutual_info_score(true_labels, pred))
        acc_list.append(clustering_accuracy(true_labels, pred))
    elapsed = time.time() - t0

    print(f"  ARI = {np.mean(ari_list):.4f} +/- {np.std(ari_list):.4f}")
    print(f"  NMI = {np.mean(nmi_list):.4f} +/- {np.std(nmi_list):.4f}")
    print(f"  ACC = {np.mean(acc_list):.4f} +/- {np.std(acc_list):.4f}")
    print(f"  Time: {elapsed:.1f}s ({len(seeds)} runs)")
    print("=" * 60)


if __name__ == "__main__":
    main()
