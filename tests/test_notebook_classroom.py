"""A interação deve conservar os dados reais e a distinção entre regra e pesos."""
import pytest
pytest.importorskip("ipywidgets")
import matplotlib
matplotlib.use("Agg")
from tools.build_classroom_demo import ROOT, load_payload
from tools.notebook_classroom import ClassroomLab


def test_direct_views_emit_native_images_without_creating_widgets(monkeypatch):
    import tools.notebook_classroom as module
    from IPython.display import Image
    emitted = []
    monkeypatch.setattr(module, "display", emitted.append)
    def no_widgets(*args, **kwargs):
        raise AssertionError("Direct display must not require a widget renderer")
    for name in ("ToggleButtons", "HTML", "Output", "Image", "VBox"):
        monkeypatch.setattr(module.W, name, no_widgets)
    lab = ClassroomLab(ROOT, load_payload(), photo_root=ROOT/"missing-test-photos")
    lab.hypothesis_static("B")
    lab.learning_static("C")
    lab.sample_static(0, .95, True)
    lab.results_view()
    lab.history_static("accuracy")
    lab.cost_static(False)
    images = [obj for obj in emitted if isinstance(obj, Image)]
    assert len(images) == 4
    assert all(obj.data.startswith(b"\x89PNG\r\n\x1a\n") for obj in images)
    assert any("Classe real:" in getattr(obj, "data", "")
               for obj in emitted if isinstance(getattr(obj, "data", None), str))


def test_direct_photo_keeps_the_recorded_sample_hash(tmp_path, monkeypatch):
    import csv
    import hashlib
    import tools.notebook_classroom as module
    from IPython.display import Image
    from PIL import Image as PILImage
    payload = load_payload()
    sample = payload["samples"][0]
    photo = tmp_path/"data/cats_and_dogs_filtered"/sample["path"]
    photo.parent.mkdir(parents=True)
    PILImage.new("RGB", (12, 12), color=(31, 47, 201)).save(photo)
    expected = photo.read_bytes()
    manifest = tmp_path/"results/metrics/split_manifest.csv"
    manifest.parent.mkdir(parents=True)
    with manifest.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["path", "sha256"])
        writer.writeheader()
        writer.writerow({"path": sample["path"], "sha256": hashlib.sha256(expected).hexdigest()})
    lab = ClassroomLab(tmp_path, payload)
    emitted = []
    monkeypatch.setattr(module, "display", emitted.append)
    lab.sample_static(0)
    assert any(isinstance(obj, Image) and obj.data == expected for obj in emitted)
    photo.write_bytes(b"incorrect image")
    emitted.clear()
    lab.sample_static(0)
    assert not any(isinstance(obj, Image) and obj.format == "jpeg" for obj in emitted)
    with pytest.raises(ValueError):
        lab.sample_static(-1)


def test_threshold_changes_decision_without_changing_probabilities():
    lab = ClassroomLab(ROOT, load_payload())
    low, high = lab.sample_state(0, 0), lab.sample_state(0, 1)
    assert low["probabilities"] == high["probabilities"]
    assert all(v == 1 for v in low["decisions"].values())
    assert all(v == 0 for v in high["decisions"].values())
    with pytest.raises(ValueError):
        lab.sample_state(0, -0.1)


def test_widget_callbacks_reveal_truth_and_reset_between_images():
    lab = ClassroomLab(ROOT, load_payload())
    lab.hypothesis_view()
    lab.hypothesis_control.value = "C"
    assert lab.hypothesis == "C"
    lab.learning_view()
    lab.method_control.value = "C"
    assert "Continuação" in lab.learning_output.value
    lab.sample_view()
    lab.label_control.value = True
    assert "acerto" in lab.prediction_output.value or "erro" in lab.prediction_output.value
    lab.threshold_control.value = .95
    assert lab.sample_state(lab.sample_control.value,.95)["probabilities"] == lab.samples[lab.sample_control.value]["p"]
    lab.sample_control.value = (lab.sample_control.value + 1) % 128
    assert not lab.label_control.value
    assert "Classe real oculta" in lab.prediction_output.value


def test_accumulated_cost_includes_parent_training():
    lab = ClassroomLab(ROOT, load_payload())
    cumulative, isolated = lab.cost_figure(True), lab.cost_figure(False)
    # Last patch stacks C above the complete parent stage B.
    assert cumulative.axes[0].patches[-1].get_x() == pytest.approx(lab.rows["B"]["stage_training_seconds"])
    assert isolated.axes[0].patches[-1].get_width() == pytest.approx(lab.rows["C"]["stage_training_seconds"])
