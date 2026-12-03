"""Verifica vazamento, subconjuntos aninhados e convenções de métricas."""
import numpy as np
import pandas as pd
import pytest

from src.dataset import split_manifest
from src.evaluate import binary_metrics


def example_manifest():
    return pd.DataFrame({"path": [f"{i}.jpg" for i in range(200)],
        "label": [i % 2 for i in range(200)], "sha256": [str(i) for i in range(200)],
        "pixel_sha256": [str(i) for i in range(200)]})


def test_split_repeated_and_disjoint():
    first = split_manifest(example_manifest(), 42, limits={"train": 40, "validation": 20, "test": 20})
    second = split_manifest(example_manifest(), 42, limits={"train": 40, "validation": 20, "test": 20})
    pd.testing.assert_frame_equal(first, second)
    groups = {s: set(first.loc[first.split == s, "pixel_sha256"]) for s in ("train", "validation", "test")}
    assert not groups["train"] & groups["test"]
    assert not groups["train"] & groups["validation"]
    assert not groups["validation"] & groups["test"]
    assert first[first.selected].groupby("split").size().to_dict() == {"train": 40, "validation": 20, "test": 20}


def test_training_size_does_not_change_test():
    small = split_manifest(example_manifest(), 42, limits={"train": 20, "test": 20})
    large = split_manifest(example_manifest(), 42, limits={"train": 40, "test": 20})
    assert set(small.loc[(small.split == "test") & small.selected, "path"]) == set(large.loc[(large.split == "test") & large.selected, "path"])
    assert set(small.loc[(small.split == "train") & small.selected, "path"]) <= set(large.loc[(large.split == "train") & large.selected, "path"])


def test_duplicate_rejected_before_split():
    frame = example_manifest()
    frame.loc[1, "pixel_sha256"] = frame.loc[0, "pixel_sha256"]
    with pytest.raises(ValueError, match="duplicatas"):
        split_manifest(frame, 42)


def test_binary_convention_and_threshold():
    metrics = binary_metrics([0, 0, 1, 1], [0.1, 0.5, 0.9, 0.4])
    assert metrics["confusion_matrix"] == [[1, 1], [1, 1]]
    assert metrics["precision"] == metrics["recall"] == metrics["f1"] == 0.5
    assert binary_metrics([0, 1], [0.1, 0.1])["precision"] == 0.0


def test_scan_removes_same_pixels(tmp_path):
    from PIL import Image
    from src.dataset import scan_images
    folder = tmp_path / "cats"
    folder.mkdir()
    image = Image.new("RGB", (12, 12), color=(31, 47, 201))
    image.save(folder / "a.jpg")
    (folder / "b.jpg").write_bytes((folder / "a.jpg").read_bytes())
    frame, rejected = scan_images(tmp_path)
    assert len(frame) == len(rejected) == 1


def test_frozen_bn_and_partial_fine_tuning(monkeypatch):
    import tensorflow as tf
    from src.models import build_model, unfreeze_top, compile_model, parameter_counts
    original = tf.keras.applications.MobileNetV2
    # Teste sem rede. Preserva a política B/C usando pesos aleatórios como fixture.
    def offline_base(**kwargs):
        kwargs["weights"] = None
        return original(**kwargs)
    monkeypatch.setattr(tf.keras.applications, "MobileNetV2", offline_base)
    config = {"seed": 42, "model": {"image_size": 32, "alpha": 1.0, "dropout": 0.2,
                                   "scratch_bn_momentum": 0.9}}
    tf.keras.utils.set_random_seed(42)
    model, base = build_model(config, pretrained=True)
    assert parameter_counts(model)["trainable_params"] == 1281
    bn = next(layer for layer in base.layers if isinstance(layer, tf.keras.layers.BatchNormalization))
    assert bn.momentum == .999  # The scratch override must not affect ImageNet B/C.
    before_mean = bn.moving_mean.numpy().copy()
    before_weights = [w.numpy().copy() for w in base.weights]
    compile_model(model, 0.001)
    x = np.random.default_rng(42).uniform(0, 255, (2, 32, 32, 3)).astype("float32")
    y = np.array([[0.], [1.]], dtype="float32")
    model.train_on_batch(x, y)
    for old, new in zip(before_weights, base.weights):
        np.testing.assert_array_equal(old, new.numpy())
    before_unfreeze = [w.numpy().copy() for w in model.weights]
    layers = unfreeze_top(base, "block_13_expand")
    assert "block_13_expand" in layers
    assert all(not l.trainable for l in base.layers if isinstance(l, tf.keras.layers.BatchNormalization))
    for old, new in zip(before_unfreeze, model.weights):
        np.testing.assert_array_equal(old, new.numpy())
    compile_model(model, 0.00001)
    top = base.get_layer("Conv_1").kernel
    before_top = top.numpy().copy()
    model.train_on_batch(x, y)
    np.testing.assert_array_equal(before_mean, bn.moving_mean.numpy())
    assert not np.array_equal(before_top, top.numpy())
    assert 1281 < parameter_counts(model)["trainable_params"] < parameter_counts(model)["total_params"]
    # Augmentation e dropout desligam em inferência.
    np.testing.assert_array_equal(model(x, training=False).numpy(), model(x, training=False).numpy())
    tf.keras.backend.clear_session()
    scratch, scratch_base = build_model(config, pretrained=False)
    scratch_bn = next(layer for layer in scratch_base.layers if isinstance(layer, tf.keras.layers.BatchNormalization))
    assert scratch_bn.momentum == .9
    before = scratch_bn.moving_variance.numpy().copy()
    compile_model(scratch, .001)
    scratch.train_on_batch(x, y)
    assert not np.array_equal(before, scratch_bn.moving_variance.numpy())
    tf.keras.backend.clear_session()
