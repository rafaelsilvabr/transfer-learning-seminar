"""A interação deve conservar os dados reais e a distinção entre regra e pesos."""
import pytest
pytest.importorskip("ipywidgets")
import matplotlib
matplotlib.use("Agg")
from tools.build_classroom_demo import ROOT, load_payload
from tools.notebook_classroom import ClassroomLab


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
