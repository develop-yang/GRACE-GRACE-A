
import os
import json
import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
DESC_DIR = os.path.join(os.path.dirname(__file__), "descriptions")


def load_descriptions(dataset_name):
    for prefix in ["claude_", "gpt_", ""]:
        path = os.path.join(DESC_DIR, f"{prefix}{dataset_name}.json")
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
    raise FileNotFoundError(
        f"No description file found for '{dataset_name}' in {DESC_DIR}"
    )


def load_dermatology():
    path = os.path.join(DATA_DIR, "dermatology", "dermatology.data")
    if not os.path.exists(path):
        return None

    df = pd.read_csv(path, header=None)
    mask = ~(df.astype(str) == "?").any(axis=1)
    df = df[mask].reset_index(drop=True)

    feature_names = [
        "erythema", "scaling", "definite-borders", "itching",
        "koebner-phenomenon", "polygonal-papules", "follicular-papules",
        "oral-mucosal-involvement", "knee-elbow-involvement",
        "scalp-involvement", "family-history", "melanin-incontinence",
        "eosinophils-infiltrate", "PNL-infiltrate",
        "fibrosis-papillary-dermis", "exocytosis", "acanthosis",
        "hyperkeratosis", "parakeratosis", "clubbing-rete-ridges",
        "elongation-rete-ridges", "thinning-suprapapillary-epidermis",
        "spongiform-pustule", "munro-microabcess",
        "focal-hypergranulosis", "disappearance-granular-layer",
        "vacuolisation-basal-layer", "spongiosis",
        "saw-tooth-rete-ridges", "band-like-infiltrate",
        "perifollicular-parakeratosis", "follicular-horn-plug",
        "inflammatory-monoluclear-infiltrate", "age",
    ]

    true_labels = LabelEncoder().fit_transform(df.iloc[:, -1].values)
    features = df.iloc[:, :-1].astype(str).values.copy()

    # Discretize the numerical attribute (age, column 33)
    age = df.iloc[:, 33].values.astype(float)
    features[:, 33] = np.where(
        age <= 20, "0-20",
        np.where(age <= 40, "21-40",
                 np.where(age <= 60, "41-60", "61+")))

    return dict(
        features=features,
        feature_names=feature_names,
        true_labels=true_labels,
        dataset_name="Dermatology",
    )
