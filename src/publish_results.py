"""Promover artefatos pequenos de uma execução completa para a pasta pública."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path


def publish(run, destination=Path("results")):
    run, destination = Path(run), Path(destination)
    complete = json.loads((run / "COMPLETE.json").read_text(encoding="utf-8"))
    summary_path = run / "metrics" / "summary.json"
    digest = hashlib.sha256(summary_path.read_bytes()).hexdigest()
    if digest != complete["summary_sha256"]:
        raise ValueError("Hash do resumo difere do registro de conclusão")
    rows = json.loads(summary_path.read_text(encoding="utf-8"))
    env = json.loads((run / "environment.json").read_text(encoding="utf-8"))
    for folder in ("metrics", "figures"):
        (destination / folder).mkdir(parents=True, exist_ok=True)
        for source in (run / folder).iterdir():
            if source.is_file() and source.suffix in (".csv", ".json", ".png"):
                shutil.copy2(source, destination / folder / source.name)
    for name in ("environment.json", "dataset.json", "config.yaml", "split_manifest.csv", "COMPLETE.json"):
        shutil.copy2(run / name, destination / "metrics" / name)
    text = f"""# Resultados efetivamente executados

Natureza: **{env['run_kind']}**. Execução concluída em {complete['completed_utc']}.
Configuração arquivada em `metrics/config.yaml`.

Foram utilizadas {rows[0]['n_train']} imagens de treino, {rows[0]['n_validation']} de
validação e {rows[0]['n_test']} de teste, compartilhadas pelas três condições.
Python {env['python'].split()[0]}, TensorFlow {env['versions']['tensorflow']},
Keras {env['versions']['keras']}. CPU: {env['cpu']}.
Dispositivos: {', '.join(d['type'] for d in env['devices'])}.

| Etapa | Épocas | Acc. treino limpo | Acc. validação | Acc. teste | Precision | Recall | F1 | Tempo etapa (s) | Tempo acumulado (s) | Parâmetros treináveis |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
"""
    for row in rows:
        text += (f"| {row['experiment']} | {row['epochs_run']} | {row['train_accuracy']:.4f} | "
                 f"{row['validation_accuracy']:.4f} | {row['test_accuracy']:.4f} | {row['test_precision']:.4f} | "
                 f"{row['test_recall']:.4f} | {row['test_f1']:.4f} | {row['stage_training_seconds']:.2f} | "
                 f"{row['cumulative_training_seconds']:.2f} | {row['trainable_params']:,} |\n")
    text += f"""
Todas as condições têm {rows[0]['total_params']:,} parâmetros de modelo. A e B são
inicializações independentes. **C continua B**, com tempo acumulado B + ajuste
fino. Precision/recall/F1 usam cão como positivo, limiar 0,5.
Loss de treino/validação e relatórios por classe estão nos CSV/JSON.

## Interpretação e limites

Esta execução é um **piloto exploratório com orçamento reduzido**, não uma
estimativa de desempenho final ou um teste de significância. A comparação
descreve somente os checkpoints e o orçamento acima. A inicialização aleatória
pode exigir mais épocas e dados para convergir. Não inferir transferência negativa
ou superioridade universal de uma única diferença de acurácia neste teste.
As matrizes de confusão e as predições permitem verificar os números individualmente.

Tempo de parede do `fit` inclui validação, tracing inicial e checkpoints, sem
download, preparação, avaliação final ou pré-treinamento externo do ImageNet.

## Gráficos

![Loss](figures/loss_curves.png)
![Acurácia](figures/accuracy_curves.png)
![Teste](figures/test_accuracy.png)
![Tempo](figures/training_time.png)
![Parâmetros](figures/trainable_parameters.png)
![Matrizes](figures/confusion_matrices.png)
![Tabela](figures/summary_table.png)

## O que ainda falta para um estudo comparativo ampliado

- Executar `configs/experiment.yaml` com o orçamento principal, preferencialmente em GPU.
- Repetir em múltiplas sementes e informar dispersão ou intervalos apropriados.
- Investigar convergência de A e comparar sob orçamento computacional controlado.
- Auditar quase duplicatas e possível sobreposição com dados de pré-treinamento.
- Atualizar os slides se esses experimentos substituírem o piloto desta entrega.

## Rastreabilidade

Resumo SHA-256: `{digest}`.
O hash dos fontes usados no treino está em `metrics/environment.json`.
O manifesto contém todas as imagens válidas, os splits e os indicadores de seleção.
Checkpoints e fotografias permanecem locais e não acompanham a cópia pública.
"""
    (destination / "REPORT.md").write_text(text, encoding="utf-8")
    print(f"Resultados promovidos de {run} para {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", required=True)
    publish(parser.parse_args().run)
