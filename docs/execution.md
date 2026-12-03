# Executar e modificar o experimento

[Início](../README.md) · [Guia de aprendizado](learning-guide.md) · [Protocolo](methodology.md)

## Exploração sem treinamento

O caminho mais rápido é o [notebook no Colab](https://colab.research.google.com/github/rafaelsilvabr/transfer-learning-seminar/blob/main/notebooks/transfer_learning_demo.ipynb).
Execute as células em ordem. A exploração funciona em CPU, usa predições
registradas e não requer instalar TensorFlow. Os controles aparecem nas células.

`BAIXAR_FOTOS = True` obtém cerca de 69 MB de imagens da fonte oficial.
`EXECUTAR_TREINO = False` mantém apenas a exploração. Ativar o treinamento
instala as dependências em um ambiente separado e cria uma nova execução.

No VS Code/Jupyter local, o modo automático emite fotos e gráficos diretamente,
sem widgets. Selecione um kernel Python, use **Run All** e altere os parâmetros
das células para explorar. Veja o [guia para VS Code](vscode.md).

## Treinamento local

Use Python **3.11 ou 3.12**. Na raiz do repositório, crie um ambiente virtual e
instale as dependências fixadas. Exemplo em PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.train --config configs/smoke.yaml
```

No Linux/macOS, ative com `source .venv/bin/activate`. O primeiro treinamento
requer internet para dados e pesos pré-treinados. GPU é opcional; no Windows
nativo, esta configuração usa CPU. Para Jupyter local, use uma instalação de
Jupyter existente e acrescente `pip install -r requirements-notebook.txt`.

## Escolha uma configuração

| Arquivo | Finalidade | Limites treino/validação/teste | Máximo de épocas A/B/C |
|---|---|---|---|
| `configs/smoke.yaml` | Verificar rapidamente o pipeline, sem avaliar qualidade | 32/16/16 | 1/1/1 |
| `configs/classroom.yaml` | Reproduzir a configuração dos resultados disponíveis | 256/64/128 | 60/3/2 |
| `configs/pilot.yaml` | Consultar a configuração exploratória original | 256/64/128 | 3/3/2 |
| `configs/experiment.yaml` | Explorar um subconjunto maior | 1200/300/450 | 10/10/5 |

Esses valores são limites; a parada antecipada pode reduzir o número de épocas.
Os resultados publicados correspondem a `classroom.yaml`, não a todos os perfis.
Os nomes dos arquivos são identificadores de configuração.

Para uma nova investigação, copie um YAML e altere seu campo `output` para um
diretório ainda não utilizado. O treinamento recusa misturar execuções em um
diretório que já contém configuração. Depois execute:

```bash
python -m src.train --config configs/minha_configuracao.yaml
python -m src.visualize --run results/runs/minha_execucao
```

O segundo comando deve apontar para o mesmo diretório escolhido em `output`.

## Parâmetros para explorar

| Campo YAML | O que controla |
|---|---|
| `data.max_train`, `max_validation`, `max_test` | Limites estratificados por divisão; `null` usa todo o conjunto disponível naquela divisão. |
| `seed`, `deterministic` | Aleatoriedade e determinismo, com limites entre plataformas. |
| `model.image_size`, `alpha` | Resolução da entrada e largura da base, comuns a A/B/C. |
| `model.fine_tune_from` | Primeiro bloco liberado em C; Batch Normalization permanece congelada. |
| `model.scratch_bn_momentum` | Momentum de Batch Normalization da base aleatória de A. |
| `training.epochs_*`, `learning_rate_*` | Limites de épocas e taxas de aprendizado por estratégia. |
| `training.batch_size`, `patience` | Tamanho do lote e paciência de parada pela validação. |
| `output`, `run_kind` | Diretório exclusivo e identificação da execução. |

## Dados e saídas

O código baixa a versão filtrada Cats vs. Dogs do tutorial TensorFlow, verifica
o SHA-256, audita leitura/duplicatas exatas e cria divisões estratificadas. Não
se trata do benchmark completo. Consulte [os termos dos dados](../THIRD_PARTY.md).

Cada execução concluída contém `COMPLETE.json`, configuração, manifesto,
predições, métricas, históricos, figuras e checkpoints. O teste é comum às três
estratégias. Dados baixados e pesos ficam fora do Git.

As cópias leves dos resultados disponíveis estão em [`results/metrics`](../results/metrics)
e [`results/figures`](../results/figures). Seus detalhes e limites estão no
[relatório](../results/REPORT.md). Para um estudo novo, defina escolhas na
validação e preserve um teste final que não participe do desenvolvimento.
