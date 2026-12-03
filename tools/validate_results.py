"""Auditar resultados publicados a partir das predições e metadados originais."""
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.evaluate import binary_metrics


def validate(root=Path("results")):
    root = Path(root)
    folder = root / "metrics"
    summary = folder / "summary.json"
    rows = json.loads(summary.read_text(encoding="utf-8"))
    done = json.loads((folder / "COMPLETE.json").read_text(encoding="utf-8"))
    assert hashlib.sha256(summary.read_bytes()).hexdigest() == done["summary_sha256"]
    manifest = pd.read_csv(folder / "split_manifest.csv")
    assert not manifest.path.duplicated().any()
    assert not manifest.sha256.duplicated().any()
    assert not manifest.pixel_sha256.duplicated().any()
    test = manifest[(manifest.split == "test") & manifest.selected]
    counts = {}
    for split in ("train", "validation", "test"):
        counts[split] = int(((manifest.split == split) & manifest.selected).sum())
    all_ids = []
    for row in rows:
        predictions = pd.read_csv(folder / f"{row['experiment']}_predictions.csv")
        assert predictions.path.tolist() == test.path.tolist()
        assert predictions.true_label.tolist() == test.label.tolist()
        all_ids.append(predictions.path.tolist())
        measured = binary_metrics(predictions.true_label, predictions.p_dog)
        for key in ("accuracy", "precision", "recall", "f1"):
            np.testing.assert_allclose(measured[key], row[f"test_{key}"], atol=1e-12)
        assert measured["confusion_matrix"] == row["test_confusion_matrix"]
        for split, n in counts.items():
            assert row[f"n_{split}"] == n
        assert np.array_equal(predictions.predicted_label, (predictions.p_dog >= 0.5).astype(int))
        assert row["trainable_params"] <= row["total_params"]
    assert all_ids[0] == all_ids[1] == all_ids[2]
    a, b, c = rows
    assert c["parent_checkpoint_sha256"] == b["checkpoint_sha256"]
    np.testing.assert_allclose(c["cumulative_training_seconds"], b["stage_training_seconds"] + c["stage_training_seconds"])
    assert len(list((root / "figures").glob("*.png"))) == 7
    env = json.loads((folder / "environment.json").read_text(encoding="utf-8"))
    source_root = root if (root / "src").is_dir() else Path(".")
    sources_match = {p: hashlib.sha256((source_root / p).read_bytes()).hexdigest() == digest
                     for p, digest in env["source_sha256"].items()}
    assert all(sources_match.values()), sources_match
    report = {"status": "passed", "checks": ["prediction_metrics", "same_test_order", "no_exact_duplicates",
        "cumulative_time", "parent_checkpoint", "seven_figures", "source_hashes"],
        "selected_counts": counts, "source_hashes_match": sources_match}
    (folder / "audit.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default="results")
    validate(Path(parser.parse_args().root))
