"""Figuras a 220 DPI; lê somente resultados de uma execução."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import ConfusionMatrixDisplay

COLORS = ["#64748B", "#087E8B", "#C46A28"]
LABELS = ["A · do zero", "B · extração", "C · ajuste fino"]


def generate_figures(output):
    output = Path(output)
    folder = output / "figures"
    folder.mkdir(exist_ok=True)
    rows = json.loads((output / "metrics" / "summary.json").read_text(encoding="utf-8"))
    plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
    qualifier = "Teste reduzido do pipeline" if rows[0]["run_kind"].startswith("smoke") else "Execução exploratória"

    def save(fig, name):
        fig.savefig(folder / f"{name}.png", dpi=220, bbox_inches="tight", facecolor="white")
        plt.close(fig)

    for key, title in (("loss", "Loss (entropia cruzada binária)"), ("accuracy", "Acurácia")):
        fig, axes = plt.subplots(1, 3, figsize=(13, 3.5), sharey=True)
        for index, (ax, row) in enumerate(zip(axes, rows)):
            hist = pd.read_csv(output / "metrics" / f"{row['experiment']}_history.csv")
            ax.plot(hist.epoch, hist[key], marker="o", color=COLORS[index], label="Treino (com augmentation)")
            ax.plot(hist.epoch, hist[f"val_{key}"], marker="s", linestyle="--", color="#182C3A", label="Validação")
            ax.set(title=LABELS[index], xlabel="Época da etapa")
            ax.set_xticks(hist.epoch)
            if key == "accuracy": ax.set_ylim(0, 1.03)
            ax.grid(alpha=0.18)
        axes[0].set_ylabel(title)
        handles, labels = axes[0].get_legend_handles_labels()
        fig.legend(handles, labels, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.05))
        fig.suptitle(f"{qualifier} · C começa no melhor checkpoint de B", fontsize=12)
        fig.tight_layout(rect=(0, 0.04, 1, 0.94))
        save(fig, f"{key}_curves")

    for key, title, filename in (("test_accuracy", "Acurácia de teste", "test_accuracy"),
                                 ("trainable_params", "Parâmetros treináveis na etapa", "trainable_parameters")):
        fig, ax = plt.subplots(figsize=(7.5, 4))
        values = [r[key] for r in rows]
        bars = ax.bar(LABELS, values, color=COLORS)
        labels = [f"{v:.1%}" if key == "test_accuracy" else f"{v:,}" for v in values]
        ax.bar_label(bars, labels=labels, padding=5)
        ax.set(ylabel=title, title=f"{qualifier} · {title}")
        ax.set_ylim(0, 1.12 if key == "test_accuracy" else max(values) * 1.17)
        ax.grid(axis="y", alpha=0.18)
        save(fig, filename)
    fig, ax = plt.subplots(figsize=(8, 4))
    stage = [r["stage_training_seconds"] for r in rows]
    accumulated = [r["cumulative_training_seconds"] - r["stage_training_seconds"] for r in rows]
    ax.bar(LABELS, accumulated, color="#B8C8CE", label="Etapa B anterior")
    bars = ax.bar(LABELS, stage, bottom=accumulated, color=COLORS, label="Etapa atual")
    ax.bar_label(bars, labels=[f"{r['cumulative_training_seconds']:.1f} s" for r in rows], padding=5)
    ax.set(ylabel="Tempo de fit (segundos)", title=f"{qualifier} · custo acumulado")
    ax.set_ylim(0, max(r["cumulative_training_seconds"] for r in rows) * 1.2)
    ax.legend(frameon=False)
    save(fig, "training_time")
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8))
    import numpy as np
    for index, (ax, row) in enumerate(zip(axes, rows)):
        ConfusionMatrixDisplay(np.array(row["test_confusion_matrix"]), display_labels=["gato", "cão"]).plot(
            ax=ax, colorbar=False, cmap="Blues", values_format="d")
        ax.set(title=LABELS[index], xlabel="Predito", ylabel="Real")
    fig.suptitle(f"{qualifier} · matrizes de confusão no teste")
    fig.tight_layout()
    save(fig, "confusion_matrices")
    frame = pd.DataFrame([{
        "Etapa": r["experiment"], "Treino": f"{r['train_accuracy']:.3f}",
        "Validação": f"{r['validation_accuracy']:.3f}", "Teste": f"{r['test_accuracy']:.3f}",
        "Precisão": f"{r['test_precision']:.3f}", "Recall": f"{r['test_recall']:.3f}",
        "F1": f"{r['test_f1']:.3f}", "Fit acum. (s)": f"{r['cumulative_training_seconds']:.1f}",
    } for r in rows])
    fig, ax = plt.subplots(figsize=(13, 2.5))
    ax.axis("off")
    table = ax.table(cellText=frame.values, colLabels=frame.columns, loc="center", cellLoc="center")
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1, 2)
    ax.set_title(f"{qualifier} · avaliação em modo de inferência", pad=12)
    save(fig, "summary_table")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", required=True)
    generate_figures(parser.parse_args().run)
