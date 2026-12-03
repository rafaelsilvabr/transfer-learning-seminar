# Resultados efetivamente executados

Natureza: **classroom_bn_revision**. Execução concluída em 2026-12-03T01:05:53.010645+00:00.
Configuração arquivada em `metrics/config.yaml`.

Foram utilizadas 256 imagens de treino, 64 de
validação e 128 de teste, compartilhadas pelas três condições.
Python 3.12.14, TensorFlow 2.20.0,
Keras 3.11.3. CPU: Intel64 Family 6 Model 170 Stepping 4, GenuineIntel.
Dispositivos: CPU.

| Etapa | Épocas | Acc. treino limpo | Acc. validação | Acc. teste | Precision | Recall | F1 | Tempo etapa (s) | Tempo acumulado (s) | Parâmetros treináveis |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 28 | 0.5820 | 0.5312 | 0.5000 | 0.5000 | 0.8438 | 0.6279 | 389.02 | 389.02 | 2,225,153 |
| B | 3 | 0.9727 | 0.9531 | 0.9219 | 0.9355 | 0.9062 | 0.9206 | 16.72 | 16.72 | 1,281 |
| C | 2 | 0.9961 | 0.9688 | 0.9453 | 0.9385 | 0.9531 | 0.9457 | 13.34 | 30.06 | 1,664,641 |

Todas as condições têm 2,259,265 parâmetros de modelo. A e B são
inicializações independentes. **C continua B**, com tempo acumulado B + ajuste
fino. Precision/recall/F1 usam cão como positivo, limiar 0,5.
Loss de treino/validação e relatórios por classe estão nos CSV/JSON.

## Diagnóstico e revisão de A

O piloto original tinha uma única saída sigmoid em todas as 128 imagens:
0,498310387. A representação final era praticamente constante em inferência.
Ele está preservado em [archive/pilot_20261020](archive/pilot_20261020), incluindo
fontes, configuração, resultados e figuras originais.

A revisão usa os mesmos dados e semente, mas permite até 60 épocas em A e
usa BN treinável com momentum 0,9. B/C continuam com BN fixa. A executou
28 épocas; o checkpoint de menor perda de validação veio da época 6.
O early stopping começa após 15 épocas e tem paciência 12; o salvamento do
melhor checkpoint considera todas as épocas, inclusive antes do warmup.

As saídas de A agora têm 128 valores distintos,
entre 0,276344568 e 0,887719452.
A acurácia continuou em **50%**. A matriz é `[[10,54],[10,54]]`: o modelo
passou a prever ambas as classes, com forte preferência por cão. O F1 de cão
subiu para 0,628, sem melhora da acurácia. Variabilidade de saída,
calibração e classificação correta são propriedades diferentes.

## Interpretação e limites

A revisão conjunta do orçamento e da BN corrigiu a saída constante. Não há
ablação que isole o efeito de cada mudança. A validação não sustentou treinar
até 60 épocas, e aumentar treino não garantiu generalização com 256 exemplos.

O teste já havia sido inspecionado no piloto e foi reutilizado nesta revisão.
Os resultados são **exploratórios**, com uma semente, poucos dados e orçamentos
distintos. Não é comparação sob custo igual nem avaliação final independente.
Não usar as diferenças como prova de superioridade universal da transferência.

O tempo de `fit` inclui validação, diagnóstico de dispersão a cada época,
tracing e checkpoints. Exclui preparação, download, avaliação final e
pré-treinamento externo. É uma medição local, sem isolamento de carga da CPU.

As predições foram reproduzidas recarregando os três checkpoints reais em
inferência. Evidência em [trained_weights_audit.json](metrics/trained_weights_audit.json).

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

Resumo SHA-256: `b2105dea1668739e8b2bf03a6f221acf71b061e2c36939f53ae9e901291447f6`.
O hash dos fontes usados no treino está em `metrics/environment.json`.
O manifesto contém todas as imagens válidas, os splits e os indicadores de seleção.
Checkpoints e fotografias permanecem locais e não acompanham a cópia pública.
