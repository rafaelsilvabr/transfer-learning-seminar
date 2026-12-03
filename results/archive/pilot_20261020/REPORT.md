# Resultados efetivamente executados

Natureza: **exploratory_pilot**. Execução concluída em 2026-10-20T14:17:55.750145+00:00.
Configuração arquivada em `metrics/config.yaml`.

Foram utilizadas 256 imagens de treino, 64 de
validação e 128 de teste, compartilhadas pelas três condições.
Python 3.12.14, TensorFlow 2.20.0,
Keras 3.11.3. CPU: Intel(R) Core(TM) Ultra 7 155H.
Dispositivos: CPU.

| Etapa | Épocas | Acc. treino limpo | Acc. validação | Acc. teste | Precision | Recall | F1 | Tempo etapa (s) | Tempo acumulado (s) | Parâmetros treináveis |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 3 | 0.5000 | 0.5000 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 54.49 | 54.49 | 2,225,153 |
| B | 3 | 0.9727 | 0.9531 | 0.9219 | 0.9355 | 0.9062 | 0.9206 | 12.22 | 12.22 | 1,281 |
| C | 2 | 0.9961 | 0.9688 | 0.9453 | 0.9385 | 0.9531 | 0.9457 | 14.41 | 26.63 | 1,664,641 |

Todas as condições têm 2,259,265 parâmetros de modelo. A e B são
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

Resumo SHA-256: `649d05aa04df101e1bb71cff6e82dc94483fdd49e28b88999709430bd9ad90cb`.
O hash dos fontes usados no treino está em `metrics/environment.json`.
O manifesto contém todas as imagens válidas, os splits e os indicadores de seleção.
Checkpoints e fotografias permanecem locais e não acompanham a cópia pública.
