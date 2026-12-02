"""Fonte oficial do tutorial TensorFlow; manifestos e divisões sem duplicatas exatas."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image, ImageOps
from sklearn.model_selection import train_test_split

DATA_URL = "https://storage.googleapis.com/tensorflow-1-public/course2/cats_and_dogs_filtered.zip"
# SHA-256 da cópia pública verificada em 20/10/2026 (68.606.236 bytes).
DATA_SHA256 = "91af24e0be191e9380dafc8710d0933fa826ec8e51f26f85c1fddba4e8018e3f"
CLASS_NAMES = ["cat", "dog"]


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download_data(directory):
    import tensorflow as tf

    directory = Path(directory).resolve()
    directory.mkdir(parents=True, exist_ok=True)
    archive = Path(tf.keras.utils.get_file(
        fname="cats_and_dogs_filtered.zip", origin=DATA_URL,
        cache_dir=str(directory), cache_subdir="downloads", extract=False,
        file_hash=DATA_SHA256, hash_algorithm="sha256",
    ))
    digest = sha256_file(archive)
    source_path = directory / "source.json"
    if source_path.exists() and json.loads(source_path.read_text())["sha256"] != digest:
        raise ValueError("O arquivo fonte mudou em relação ao registro local.")
    root = directory / "cats_and_dogs_filtered"
    if not root.exists():
        import zipfile
        with zipfile.ZipFile(archive) as zipped:
            # Não permitir nomes que escapem do diretório de dados.
            for member in zipped.infolist():
                target = (directory / member.filename).resolve()
                if not target.is_relative_to(directory):
                    raise ValueError("Caminho inseguro no ZIP")
            zipped.extractall(directory)
    source_path.write_text(json.dumps({"url": DATA_URL, "sha256": digest,
        "bytes": archive.stat().st_size, "source": "TensorFlow tutorial filtered Cats vs Dogs"}, indent=2))
    return root, json.loads(source_path.read_text())


def scan_images(root):
    """Deduplica bytes e pixels RGB, rejeitando rótulos conflitantes."""
    root = Path(root)
    rows, rejected, seen = [], [], {}
    for path in sorted(root.rglob("*.jpg")):
        if path.parent.name not in ("cats", "dogs"):
            continue
        label = int(path.parent.name == "dogs")
        try:
            with Image.open(path) as image:
                image = ImageOps.exif_transpose(image).convert("RGB")
                pixel_hash = hashlib.sha256(str(image.size).encode() + image.tobytes()).hexdigest()
        except (OSError, ValueError) as exc:
            rejected.append({"path": str(path.relative_to(root)), "reason": str(exc)})
            continue
        if pixel_hash in seen:
            if seen[pixel_hash] != label:
                raise ValueError("Imagem duplicada com rótulo conflitante")
            rejected.append({"path": str(path.relative_to(root)), "reason": "duplicate_rgb"})
            continue
        seen[pixel_hash] = label
        rows.append({"path": path.relative_to(root).as_posix(), "label": label,
                     "sha256": sha256_file(path), "pixel_sha256": pixel_hash})
    if not rows:
        raise ValueError("Nenhuma imagem válida encontrada")
    return pd.DataFrame(rows), rejected


def split_manifest(frame, seed, train_fraction=0.7, validation_fraction=0.15, limits=None):
    """Dividir antes de selecionar subconjuntos mantém o teste fixo ao variar n_train."""
    if not (0 < train_fraction < 1 and 0 < validation_fraction < 1 - train_fraction):
        raise ValueError("Frações devem ser positivas e somar menos de 1")
    if frame.pixel_sha256.duplicated().any() or frame.sha256.duplicated().any():
        raise ValueError("Remova duplicatas antes de dividir os dados")
    n_train = round(len(frame) * train_fraction)
    n_validation = round(len(frame) * validation_fraction)
    train, remainder = train_test_split(frame, train_size=n_train,
        stratify=frame.label, random_state=seed)
    val, test = train_test_split(remainder,
        train_size=n_validation,
        stratify=remainder.label, random_state=seed)
    parts = []
    limits = limits or {}
    for name, part in (("train", train), ("validation", val), ("test", test)):
        part = part.sort_values("path").copy()
        limit = limits.get(name)
        if limit is not None and (not isinstance(limit, int) or limit < 2):
            raise ValueError("Limites devem ser inteiros >= 2 ou null")
        if limit is not None and limit < len(part):
            selected, _ = train_test_split(part, train_size=limit,
                stratify=part.label, random_state=seed)
            part["selected"] = part.index.isin(selected.index)
        else:
            part["selected"] = True
        part["split"] = name
        parts.append(part)
    return pd.concat(parts).sort_values("path").reset_index(drop=True)


def make_dataset(manifest, root, split, image_size, batch_size, seed, shuffle=False):
    """Sem augmentation aqui: camadas aleatórias do modelo só atuam no fit."""
    import tensorflow as tf

    rows = manifest[(manifest.split == split) & manifest.selected]
    paths = [str(Path(root) / path) for path in rows.path]
    ds = tf.data.Dataset.from_tensor_slices((paths, rows.label.to_numpy(dtype=np.float32)))
    options = tf.data.Options()
    options.experimental_deterministic = True
    options.threading.private_threadpool_size = 2
    ds = ds.with_options(options)

    def decode(path, label):
        image = tf.io.decode_jpeg(tf.io.read_file(path), channels=3)
        image = tf.image.resize(image, (image_size, image_size), antialias=True)
        return image, tf.reshape(label, (1,))

    ds = ds.map(decode, num_parallel_calls=2)
    # Sem cache de todas as imagens: mantém uso de RAM previsível no Colab.
    if shuffle:
        ds = ds.shuffle(len(rows), seed=seed, reshuffle_each_iteration=True)
    return ds.batch(batch_size).prefetch(1)
