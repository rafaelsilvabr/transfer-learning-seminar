"""Executar A, B e B→C. CLI: python -m src.train --config configs/experiment.yaml."""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import yaml


def dump_json(path, value):
    Path(path).write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding="utf-8")


def run(config_path):
    config = yaml.safe_load(Path(config_path).read_text(encoding="utf-8"))
    os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
    os.environ.setdefault("KERAS_HOME", str(Path(config["data"]["directory"]).resolve() / "keras"))
    os.environ.setdefault("MPLCONFIGDIR", str(Path(config["data"]["directory"]).resolve() / "matplotlib"))
    if config["deterministic"]:
        os.environ["TF_DETERMINISTIC_OPS"] = "1"
    import tensorflow as tf
    from .dataset import download_data, scan_images, split_manifest, make_dataset, sha256_file
    from .models import build_model, compile_model, unfreeze_top, parameter_counts
    from .evaluate import evaluate_model
    from .visualize import generate_figures

    tf.config.threading.set_inter_op_parallelism_threads(config.get("threads", 4))
    tf.config.threading.set_intra_op_parallelism_threads(config.get("threads", 4))
    if config["deterministic"]:
        tf.config.experimental.enable_op_determinism()
    output = Path(config["output"])
    # Impedir mistura acidental entre execuções e resultados parciais.
    output.mkdir(parents=True, exist_ok=True)
    if (output / "config.yaml").exists():
        raise FileExistsError(f"Execução já existe: {output}. Use outro caminho em output.")
    for directory in ("metrics", "figures", "checkpoints"):
        (output / directory).mkdir(exist_ok=True)
    (output / "config.yaml").write_text(yaml.safe_dump(config), encoding="utf-8")
    versions = {name: importlib.metadata.version(name) for name in (
        "tensorflow", "keras", "numpy", "pandas", "scikit-learn", "matplotlib", "PyYAML", "Pillow")}
    try:
        cpu = subprocess.check_output(["powershell", "-NoProfile", "-Command",
            "(Get-CimInstance Win32_Processor).Name"], text=True).strip() if sys.platform == "win32" else platform.processor()
    except (OSError, subprocess.SubprocessError):
        cpu = platform.processor()
    metadata = {"started_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version, "platform": platform.platform(), "cpu": cpu,
        "logical_cpu_count": os.cpu_count(), "versions": versions,
        "devices": [{"name": d.name, "type": d.device_type} for d in tf.config.list_physical_devices()],
        "tensorflow_build": tf.sysconfig.get_build_info(), "run_kind": config["run_kind"],
        "command": sys.argv, "config_sha256": hashlib.sha256(Path(config_path).read_bytes()).hexdigest(),
        "source_sha256": {p.as_posix(): sha256_file(p) for p in sorted(Path("src").glob("*.py"))},
        "timing_scope": "model.fit: treino, validação, tracing inicial e escrita de checkpoints. Exclui download, construção e avaliação final."}
    dump_json(output / "environment.json", metadata)
    root, source = download_data(config["data"]["directory"])
    frame, rejected = scan_images(root)
    data = config["data"]
    manifest = split_manifest(frame, config["seed"], data["train_fraction"], data["validation_fraction"],
        {"train": data["max_train"], "validation": data["max_validation"], "test": data["max_test"]})
    manifest.to_csv(output / "split_manifest.csv", index=False)
    dump_json(output / "dataset.json", {"source": source, "rejected": rejected,
        "counts": manifest[manifest.selected].groupby(["split", "label"]).size().rename("n").reset_index().to_dict("records"),
        "manifest_sha256": sha256_file(output / "split_manifest.csv")})
    size, batch, seed = config["model"]["image_size"], config["training"]["batch_size"], config["seed"]

    def datasets(shuffle=False):
        return {split: make_dataset(manifest, root, split, size, batch, seed,
                    shuffle=shuffle and split == "train") for split in ("train", "validation", "test")}

    records = []

    class ValidationPredictionMonitor(tf.keras.callbacks.Callback):
        """Diagnose constant outputs on validation, never on the test set."""
        def __init__(self, dataset, base):
            super().__init__()
            self.dataset, self.base = dataset, base

        def on_epoch_end(self, epoch, logs=None):
            import numpy as np
            probabilities = np.concatenate([
                self.model(images, training=False).numpy().reshape(-1)
                for images, _ in self.dataset])
            logs["val_probability_min"] = float(probabilities.min())
            logs["val_probability_max"] = float(probabilities.max())
            logs["val_probability_std"] = float(probabilities.std())
            logs["val_predicted_dog_fraction"] = float((probabilities >= .5).mean())
            bn = [layer for layer in self.base.layers
                  if isinstance(layer, tf.keras.layers.BatchNormalization)]
            logs["bn_first_moving_variance_mean"] = float(bn[0].moving_variance.numpy().mean())
            logs["bn_last_moving_variance_mean"] = float(bn[-1].moving_variance.numpy().mean())
            print(f"Validation outputs epoch {epoch+1}: "
                  f"min={probabilities.min():.6f}, max={probabilities.max():.6f}, "
                  f"std={probabilities.std():.6f}", flush=True)

    def fit_stage(model, base, name, epochs, learning_rate, cumulative=0, parent=None):
        compile_model(model, learning_rate)
        ds = datasets(shuffle=True)
        path = output / "checkpoints" / f"{name}.weights.h5"
        warmup = config["training"].get("warmup_epochs_scratch", 0) if name == "A" else 0
        patience = config["training"].get("patience_scratch", config["training"]["patience"]) if name == "A" else config["training"]["patience"]
        callbacks = [tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=patience,
                         start_from_epoch=warmup, mode="min", restore_best_weights=True),
            tf.keras.callbacks.ModelCheckpoint(str(path), monitor="val_loss", mode="min",
                         save_best_only=True, save_weights_only=True),
            tf.keras.callbacks.TerminateOnNaN()]
        if config["training"].get("monitor_validation_outputs", False):
            callbacks.insert(0, ValidationPredictionMonitor(ds["validation"], base))
        counts = parameter_counts(model)
        started = time.perf_counter()
        history = model.fit(ds["train"], validation_data=ds["validation"], epochs=epochs,
                           callbacks=callbacks, verbose=config["training"]["verbose"])
        elapsed = time.perf_counter() - started
        if not path.exists():
            raise RuntimeError(f"Nenhum checkpoint válido para {name}")
        model.load_weights(path)
        hist = pd.DataFrame(history.history)
        hist.insert(0, "epoch", range(1, len(hist) + 1))
        hist.to_csv(output / "metrics" / f"{name}_history.csv", index=False)
        row = {"experiment": name, "parent": parent, "run_kind": config["run_kind"],
            "epochs_run": len(hist), "best_epoch": int(hist.val_loss.idxmin()) + 1,
            "learning_rate": learning_rate, "stage_training_seconds": elapsed,
            "cumulative_training_seconds": cumulative + elapsed, **counts,
            "checkpoint_sha256": sha256_file(path),
            "parent_checkpoint_sha256": sha256_file(output / "checkpoints" / f"{parent}.weights.h5") if parent else None,
            "trainable_base_layers": [l.name for l in base.layers if l.trainable and l.weights],
            "bn_momentum": sorted({l.momentum for l in base.layers if isinstance(l, tf.keras.layers.BatchNormalization)}),
            "early_stopping_start_from_epoch": warmup, "early_stopping_patience": patience}
        records.append(row)
        dump_json(output / "metrics" / f"{name}_training.json", row)
        return elapsed

    t = config["training"]
    tf.keras.utils.set_random_seed(seed)
    model, base = build_model(config, pretrained=False)
    fit_stage(model, base, "A", t["epochs_scratch"], t["learning_rate_scratch"])
    del model, base
    tf.keras.backend.clear_session()
    tf.keras.utils.set_random_seed(seed)
    model, base = build_model(config, pretrained=True)
    b_time = fit_stage(model, base, "B", t["epochs_features"], t["learning_rate_features"])
    # O modelo tem os melhores pesos de B. A mesma instância inicia C.
    unfreeze_top(base, config["model"]["fine_tune_from"])
    fit_stage(model, base, "C", t["epochs_finetune"], t["learning_rate_finetune"], b_time, "B")
    del model, base
    tf.keras.backend.clear_session()
    # Somente agora abrir o teste, depois de encerrar TODAS as decisões de treino.
    clean = datasets()
    selected_test = manifest[(manifest.split == "test") & manifest.selected]
    for row in records:
        tf.keras.utils.set_random_seed(seed)
        # weights=None evita qualquer dependência adicional de rede na avaliação.
        model, base = build_model(config, pretrained=False)
        compile_model(model, 0.001)
        model.load_weights(output / "checkpoints" / f"{row['experiment']}.weights.h5")
        row.update(evaluate_model(model, clean, selected_test, output, row["experiment"]))
        row["n_train"] = int(((manifest.split == "train") & manifest.selected).sum())
        row["n_validation"] = int(((manifest.split == "validation") & manifest.selected).sum())
        row["n_test"] = len(selected_test)
        dump_json(output / "metrics" / f"{row['experiment']}.json", row)
        del model, base
        tf.keras.backend.clear_session()
    summary = pd.DataFrame([{k: v for k, v in row.items() if not isinstance(v, (list, dict))} for row in records])
    summary.to_csv(output / "metrics" / "summary.csv", index=False)
    dump_json(output / "metrics" / "summary.json", records)
    generate_figures(output)
    dump_json(output / "COMPLETE.json", {"completed_utc": datetime.now(timezone.utc).isoformat(),
        "run_kind": config["run_kind"], "experiments": ["A", "B", "C"],
        "summary_sha256": sha256_file(output / "metrics" / "summary.json")})
    print(summary[["experiment", "test_accuracy", "test_f1", "stage_training_seconds", "cumulative_training_seconds"]].to_string(index=False))
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="configs/experiment.yaml")
    run(parser.parse_args().config)
