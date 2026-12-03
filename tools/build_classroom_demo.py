"""Gerar a demonstração de aula com predições arquivadas, sem treinar ou baixar dados."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]


def load_payload(metrics_dir=None):
    folder = Path(metrics_dir) if metrics_dir else ROOT / "results/metrics"
    summary_bytes = (folder / "summary.json").read_bytes()
    marker = folder / "COMPLETE.json"
    if not marker.is_file():
        marker = folder.parent / "COMPLETE.json"
    complete = json.loads(marker.read_text(encoding="utf-8"))
    digest = hashlib.sha256(summary_bytes).hexdigest()
    if digest != complete["summary_sha256"]:
        raise ValueError("Resumo diferente da execução concluída")
    rows = json.loads(summary_bytes)
    if [r["experiment"] for r in rows] != ["A", "B", "C"]:
        raise ValueError("A demonstração exige as etapas A, B e C, nessa ordem")
    datasets = {}
    for row in rows:
        with (folder / f"{row['experiment']}_predictions.csv").open(encoding="utf-8", newline="") as stream:
            records = list(csv.DictReader(stream))
        if len(records) != row["n_test"]:
            raise ValueError("Contagem de predições inconsistente")
        for record in records:
            path = PurePosixPath(record["path"])
            probability = float(record["p_dog"])
            if path.is_absolute() or ".." in path.parts or "\\" in record["path"] or ":" in record["path"]:
                raise ValueError("Caminho de imagem inválido")
            if not 0 <= probability <= 1:
                raise ValueError("Probabilidade inválida")
            if int(record["predicted_label"]) != int(probability >= 0.5):
                raise ValueError("Rótulo registrado não coincide com o limiar 0,5")
        datasets[row["experiment"]] = records
    keys = lambda data: [(r["path"], int(float(r["true_label"]))) for r in data]
    if not keys(datasets["A"]) == keys(datasets["B"]) == keys(datasets["C"]):
        raise ValueError("As três estratégias precisam usar as mesmas imagens na mesma ordem")
    samples = []
    for i, (path, label) in enumerate(keys(datasets["A"])):
        samples.append({"id": i, "path": path, "label": label,
                        "image": "../data/cats_and_dogs_filtered/" + quote(path, safe="/"),
                        "p": {name: float(data[i]["p_dog"]) for name, data in datasets.items()}})
    # Prevent stale summaries from being shown alongside unrelated individual predictions.
    for row in rows:
        correct = sum(int(s["p"][row["experiment"]] >= 0.5) == s["label"] for s in samples)
        if abs(correct / len(samples) - row["test_accuracy"]) > 1e-12:
            raise ValueError("Acurácia do resumo não coincide com as predições")
    b, c = rows[1:]
    if c["parent_checkpoint_sha256"] != b["checkpoint_sha256"]:
        raise ValueError("C não identifica o checkpoint pai de B")
    if abs(c["cumulative_training_seconds"] - b["stage_training_seconds"] - c["stage_training_seconds"]) > 1e-9:
        raise ValueError("Custo acumulado inconsistente")
    keep = ("experiment", "best_epoch", "test_accuracy", "test_precision", "test_recall", "test_f1",
            "test_confusion_matrix", "stage_training_seconds", "cumulative_training_seconds",
            "trainable_params", "total_params", "epochs_run", "n_train", "n_validation", "n_test")
    return {"run_kind": rows[0]["run_kind"], "summary_sha256": digest,
            "completed_utc": complete["completed_utc"],
            "rows": [{**{key: row[key] for key in keep},
                      "bn_momentum": row.get("bn_momentum")} for row in rows], "samples": samples}


def build():
    payload = load_payload()
    if (payload["run_kind"] != "classroom_bn_revision"
            or [r["epochs_run"] for r in payload["rows"]][1:] != [3, 2]
            or [payload["rows"][0][k] for k in ("n_train", "n_validation", "n_test")] != [256, 64, 128]):
        raise ValueError("Atualize a narrativa antes de substituir a revisão 256/64/128 com B/C em 3/2 épocas")
    source = (ROOT / "demo/classroom.template.html").read_text(encoding="utf-8")
    if source.count("__CLASSROOM_DATA__") != 1:
        raise ValueError("Marcador de dados ausente ou duplicado")
    data = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    target = ROOT / "demo/index.html"
    target.write_text(source.replace("__CLASSROOM_DATA__", data), encoding="utf-8")
    print(f"Demonstração gerada: {target}. {len(payload['samples'])} predições reais por estratégia.")
    return target


if __name__ == "__main__":
    build()
