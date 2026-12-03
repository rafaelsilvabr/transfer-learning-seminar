"""A demonstração não pode misturar resumos e predições de execuções distintas."""
import csv
import hashlib
import json
import shutil
from pathlib import Path

import pytest

from tools.build_classroom_demo import ROOT, load_payload


@pytest.fixture
def metrics_copy(tmp_path):
    source = ROOT / "results/metrics"
    for name in ("summary.json", "COMPLETE.json", "A_predictions.csv", "B_predictions.csv", "C_predictions.csv"):
        shutil.copyfile(source / name, tmp_path / name)
    return tmp_path


def mutate_predictions(folder, experiment, change):
    path = folder / f"{experiment}_predictions.csv"
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        fields, rows = reader.fieldnames, list(reader)
    change(rows)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def test_classroom_references_real_common_test():
    payload = load_payload()
    assert len(payload["samples"]) == 128
    assert all(0 <= r["test_accuracy"] <= 1 for r in payload["rows"])
    assert {s["label"] for s in payload["samples"]} == {0, 1}
    assert all(set(s["p"]) == {"A", "B", "C"} for s in payload["samples"])


def test_original_pilot_remains_identifiable():
    payload = load_payload(ROOT / "results/archive/pilot_20261020/metrics")
    assert [r["test_accuracy"] for r in payload["rows"]] == [0.5, 118 / 128, 121 / 128]
    assert len({s["p"]["A"] for s in payload["samples"]}) == 1


def test_classroom_rejects_different_image_order(metrics_copy):
    def swap(rows):
        rows[0], rows[1] = rows[1], rows[0]
    mutate_predictions(metrics_copy, "B", swap)
    with pytest.raises(ValueError, match="mesmas imagens"):
        load_payload(metrics_copy)


def test_classroom_rejects_unsafe_photo_reference(metrics_copy):
    mutate_predictions(metrics_copy, "A", lambda rows: rows[0].update(path="../../outside.jpg"))
    with pytest.raises(ValueError, match="Caminho"):
        load_payload(metrics_copy)


def test_classroom_rejects_invalid_probability(metrics_copy):
    mutate_predictions(metrics_copy, "B", lambda rows: rows[0].update(p_dog="nan"))
    with pytest.raises(ValueError, match="Probabilidade"):
        load_payload(metrics_copy)


def test_classroom_rejects_stale_summary(metrics_copy):
    path = metrics_copy / "summary.json"
    path.write_bytes(path.read_bytes() + b" ")
    with pytest.raises(ValueError, match="Resumo diferente"):
        load_payload(metrics_copy)


def test_classroom_rejects_false_cumulative_cost(metrics_copy):
    path = metrics_copy / "summary.json"
    rows = json.loads(path.read_text(encoding="utf-8"))
    rows[2]["cumulative_training_seconds"] = rows[2]["stage_training_seconds"]
    path.write_text(json.dumps(rows), encoding="utf-8")
    marker = metrics_copy / "COMPLETE.json"
    complete = json.loads(marker.read_text(encoding="utf-8"))
    complete["summary_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    marker.write_text(json.dumps(complete), encoding="utf-8")
    with pytest.raises(ValueError, match="Custo acumulado"):
        load_payload(metrics_copy)
