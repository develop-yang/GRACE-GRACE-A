
import os
import numpy as np


# ============================================================================
# Encoder
# ============================================================================

class SemanticEncoder:

    def __init__(self, st_model):
        self.model = st_model
        self.embedding_dim = st_model.get_sentence_embedding_dimension()
        self._cache = {}

    def encode(self, text):
        """Encode a single text string; results are cached."""
        if text in self._cache:
            return self._cache[text]
        emb = self.model.encode(text, convert_to_numpy=True)
        self._cache[text] = emb
        return emb


PRETRAIN_DEFAULTS = {
    "temperature": 0.05,
    "learning_rate": 2e-5,
    "epochs": 3,
    "batch_size": 32,
    "warmup_ratio": 0.1,
    "max_seq_length": 256,
}


def collect_descriptions_for_training(descriptions):
    seen = set()
    texts = []
    for text in descriptions.values():
        if text not in seen:
            seen.add(text)
            texts.append(text)
    return texts


def pretrain_encoder(all_texts, config=None, device=None):
    import torch
    import torch.nn.functional as F
    from torch.utils.data import Dataset, DataLoader
    from transformers import (
        AutoTokenizer, AutoModel, get_linear_schedule_with_warmup,
    )
    from sentence_transformers import SentenceTransformer, models

    if config is None:
        config = PRETRAIN_DEFAULTS.copy()
    else:
        merged = PRETRAIN_DEFAULTS.copy()
        merged.update(config)
        config = merged

    if device is None:
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    else:
        device = torch.device(device)

    # Dataset
    class _TextDataset(Dataset):
        def __init__(self, texts):
            self.texts = texts
        def __len__(self):
            return len(self.texts)
        def __getitem__(self, idx):
            return self.texts[idx]

    model_name = "sentence-transformers/all-mpnet-base-v2"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModel.from_pretrained(model_name).to(device)
    model.train()

    loader = DataLoader(
        _TextDataset(all_texts),
        batch_size=config["batch_size"],
        shuffle=True,
        drop_last=True,
    )

    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=config["learning_rate"],
        weight_decay=0.01,
    )
    total_steps = len(loader) * config["epochs"]
    warmup_steps = int(total_steps * config["warmup_ratio"])
    scheduler = get_linear_schedule_with_warmup(
        optimizer, warmup_steps, total_steps
    )

    def _mean_pooling(output, attention_mask):
        tok_emb = output.last_hidden_state
        mask_exp = attention_mask.unsqueeze(-1).expand(tok_emb.size()).float()
        return torch.sum(tok_emb * mask_exp, 1) / torch.clamp(
            mask_exp.sum(1), min=1e-9
        )

    # Training loop
    for epoch in range(config["epochs"]):
        total_loss, n_batch = 0.0, 0
        for batch_texts in loader:
            enc1 = tokenizer(
                batch_texts, padding=True, truncation=True,
                max_length=config["max_seq_length"], return_tensors="pt",
            ).to(device)
            enc2 = tokenizer(
                batch_texts, padding=True, truncation=True,
                max_length=config["max_seq_length"], return_tensors="pt",
            ).to(device)

            # Two forward passes with different dropout masks
            e1 = F.normalize(
                _mean_pooling(model(**enc1), enc1["attention_mask"]),
                p=2, dim=1,
            )
            e2 = F.normalize(
                _mean_pooling(model(**enc2), enc2["attention_mask"]),
                p=2, dim=1,
            )

            sim = torch.mm(e1, e2.t()) / config["temperature"]
            labels = torch.arange(sim.size(0), device=device)
            loss = F.cross_entropy(sim, labels)

            optimizer.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            optimizer.step()
            scheduler.step()
            total_loss += loss.item()
            n_batch += 1

        avg_loss = total_loss / max(n_batch, 1)
        print(f"  [InfoNCE] Epoch {epoch + 1}/{config['epochs']}: "
              f"loss={avg_loss:.4f}")

    save_dir = os.path.join(
        os.path.dirname(__file__), "..", ".pretrained_encoder"
    )
    os.makedirs(save_dir, exist_ok=True)
    model.cpu().save_pretrained(save_dir)
    tokenizer.save_pretrained(save_dir)

    word_model = models.Transformer(
        save_dir, max_seq_length=config["max_seq_length"]
    )
    pool_model = models.Pooling(
        word_model.get_word_embedding_dimension(),
        pooling_mode_mean_tokens=True,
    )
    norm_model = models.Normalize()
    st = SentenceTransformer(
        modules=[word_model, pool_model, norm_model], device="cpu"
    )

    return SemanticEncoder(st)
