"""A mesma arquitetura e pré-processamento, com três políticas de treinamento."""
from __future__ import annotations

import numpy as np
import tensorflow as tf
from tensorflow import keras


def build_model(config, pretrained):
    cfg = config["model"]
    seed = config["seed"]
    size = cfg["image_size"]
    base = keras.applications.MobileNetV2(input_shape=(size, size, 3),
        alpha=cfg["alpha"], include_top=False,
        weights="imagenet" if pretrained else None)
    base.trainable = not pretrained
    # Override only for a newly trained random base. ImageNet statistics in B/C
    # retain the original configuration and remain frozen by the protocol.
    if not pretrained and "scratch_bn_momentum" in cfg:
        momentum = float(cfg["scratch_bn_momentum"])
        if not 0 <= momentum < 1:
            raise ValueError("scratch_bn_momentum deve estar em [0, 1)")
        for layer in base.layers:
            if isinstance(layer, keras.layers.BatchNormalization):
                layer.momentum = momentum
    inputs = keras.Input(shape=(size, size, 3), name="rgb_0_255")
    x = keras.Sequential([
        keras.layers.RandomFlip("horizontal", seed=seed),
        keras.layers.RandomRotation(0.05, seed=seed + 1),
        keras.layers.RandomZoom(0.1, seed=seed + 2),
    ], name="train_only_augmentation")(inputs)
    # Exatamente preprocess_input do MobileNetV2 para RGB em [0,255].
    x = keras.layers.Rescaling(1 / 127.5, offset=-1, name="mobilenet_preprocessing")(x)
    # A atualiza BN normalmente. B/C preservam as estatísticas do ImageNet.
    x = base(x, training=False) if pretrained else base(x)
    x = keras.layers.GlobalAveragePooling2D(name="global_pool")(x)
    x = keras.layers.Dropout(cfg["dropout"], seed=seed, name="dropout")(x)
    outputs = keras.layers.Dense(1, activation="sigmoid", name="dog_probability",
        kernel_initializer=keras.initializers.GlorotUniform(seed=seed))(x)
    return keras.Model(inputs, outputs, name="mobilenetv2_binary"), base


def unfreeze_top(base, from_layer):
    names = [layer.name for layer in base.layers]
    if from_layer not in names:
        raise ValueError(f"Camada inexistente: {from_layer}")
    boundary = names.index(from_layer)
    base.trainable = True
    for index, layer in enumerate(base.layers):
        layer.trainable = index >= boundary and not isinstance(layer, keras.layers.BatchNormalization)
    return [layer.name for layer in base.layers if layer.trainable and layer.weights]


def compile_model(model, learning_rate):
    # Recompilar após mudar trainable e iniciar novo otimizador na etapa C.
    model.compile(optimizer=keras.optimizers.Adam(learning_rate),
        loss=keras.losses.BinaryCrossentropy(),
        metrics=[keras.metrics.BinaryAccuracy(name="accuracy")])


def parameter_counts(model):
    return {"total_params": int(sum(np.prod(w.shape) for w in model.weights)),
            "trainable_params": int(sum(np.prod(w.shape) for w in model.trainable_weights))}
