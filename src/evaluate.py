"""Métricas sem augmentation, limiar fixo 0.5 e cão como classe positiva."""
import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score, confusion_matrix, precision_recall_fscore_support,
                             classification_report)


def binary_metrics(labels, probabilities):
    labels = np.asarray(labels).reshape(-1).astype(int)
    probabilities = np.asarray(probabilities).reshape(-1)
    predicted = (probabilities >= 0.5).astype(int)
    precision, recall, f1, _ = precision_recall_fscore_support(
        labels, predicted, average="binary", zero_division=0)
    return {"accuracy": float(accuracy_score(labels, predicted)),
        "precision": float(precision), "recall": float(recall), "f1": float(f1),
        "confusion_matrix": confusion_matrix(labels, predicted, labels=[0, 1]).tolist(),
        "classification_report": classification_report(labels, predicted,
            labels=[0, 1], target_names=["cat", "dog"], output_dict=True, zero_division=0)}


def evaluate_model(model, datasets, test_rows, output, experiment):
    metrics = {}
    for split in ("train", "validation"):
        clean = model.evaluate(datasets[split], verbose=0, return_dict=True)
        metrics.update({f"{split}_{key}": float(value) for key, value in clean.items()})
    labels, probabilities = [], []
    # Uma única passagem mantém pareamento correto sem depender de shuffle.
    for images, targets in datasets["test"]:
        probabilities.extend(np.asarray(model(images, training=False)).reshape(-1).tolist())
        labels.extend(np.asarray(targets).reshape(-1).tolist())
    test = binary_metrics(labels, probabilities)
    metrics.update({f"test_{key}": value for key, value in test.items()})
    pd.DataFrame({"path": test_rows.path.tolist(), "true_label": labels,
        "p_dog": probabilities, "predicted_label": (np.array(probabilities) >= 0.5).astype(int)
    }).to_csv(output / "metrics" / f"{experiment}_predictions.csv", index=False)
    return metrics
