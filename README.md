# Transfer Learning em Redes Neurais

Seminário de doutorado de **45 minutos**, em português, com experimento em
classificação de imagens por **MobileNetV2 + TensorFlow/Keras**.

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rafaelsilvabr/transfer-learning-seminar/blob/main/notebooks/transfer_learning_demo.ipynb)

O projeto compara treinamento do zero, feature extraction e fine-tuning em Cats
vs. Dogs. O objetivo é relacionar desempenho, quantidade de dados e custo local
de adaptação. As conclusões respeitam o tamanho e o orçamento da execução.

**Revisão de A:** a execução atual usa 28/3/2 épocas e BN de A com momentum 0,9.
O melhor checkpoint de A veio da época 6. Suas 128 saídas agora variam de
0,276345 a 0,887719; a acurácia permaneceu em 50%. O piloto original, com saída
constante, está preservado em [`results/archive/pilot_20261020`](results/archive/pilot_20261020).
O teste foi reutilizado nesta revisão exploratória. Os orçamentos de A/B/C diferem.

## Entregáveis

- [`docs/classroom_demo.md`](docs/classroom_demo.md): como usar o protótipo em sala, explorar sem treinar e repetir o experimento.
- [`presentation/slides.pptx`](presentation/slides.pptx): 37 slides editáveis, com notas do apresentador.
- [`presentation/ufg_template.pptx`](presentation/ufg_template.pptx): capa e layout INF/UFG derivados do modelo fornecido pelo apresentador, sem o conteúdo do projeto de doutorado original.
- [`presentation/roteiro.md`](presentation/roteiro.md): falas sugeridas para 45 minutos, com pausas, transições e perguntas prováveis.
- [`presentation/assets/README.md`](presentation/assets/README.md): ilustrações para projeção em sala de aula, usos e prompts.
- [`presentation/references.bib`](presentation/references.bib): bibliografia verificada.
- [`docs/mathematical_foundations.md`](docs/mathematical_foundations.md): formulação de domínio/tarefa, objetivos de otimização, derivação da cabeça logística e hipóteses da teoria de adaptação.
- [`notebooks/transfer_learning_demo.ipynb`](notebooks/transfer_learning_demo.ipynb): notebook guiado, com exploração como padrão e novo treinamento opcional.
- [`docs/methodology.md`](docs/methodology.md): protocolo, definição das métricas e limitações.
- [`results/REPORT.md`](results/REPORT.md): resultados efetivamente executados e pendências.

## Conceito e estratégias

A apresentação começa com aplicações publicadas em imagens médicas, doenças de
plantas, indicadores estimados por satélite, transferência de CNNs entre mercados
financeiros e previsão de tráfego celular entre cidades. Os seis slides de contexto acrescentam-se aos 24 anteriores; dois slides adicionais orientam a atividade no Colab, e três antecipam as motivações, os regimes de rótulos e a comparação dos métodos. Depois desenvolve a intuição de reutilizar uma representação, introduz
domínio/tarefa e o classificador antes das funções de perda e da otimização, e
depois especializa a discussão no protocolo e nos resultados. A duração de 45
minutos inclui explicações e pausas de leitura. Perguntas finais ficam além
desse tempo; o roteiro também indica uma redução para 40 minutos de exposição.

Transfer Learning reutiliza conhecimento aprendido em uma tarefa ou domínio de
origem para apoiar uma tarefa de destino. Neste caso, uma CNN aprende
representações no ImageNet e fornece a base para distinguir gatos e cães.
Características reutilizáveis podem reduzir a quantidade de rótulos e o esforço
de otimização no destino. O benefício depende da relação entre origem e alvo.

| Experimento | Inicialização e pesos atualizados |
|---|---|
| **A — Do zero** | MobileNetV2 sem pesos externos, base e cabeça aprendem do início. |
| **B — Feature Extraction** | Base do ImageNet congelada. Só a nova cabeça binária aprende. |
| **C — Fine-Tuning** | Continua o melhor checkpoint de B. Atualiza cabeça e blocos superiores a partir de `block_13_expand`, com LR 100 vezes menor. |

C **não é treinamento independente**. Seu tempo acumulado inclui B.
Congelamento impede atualizações dos pesos da base, mas seu forward pass continua
necessário. Em C, Batch Normalization mantém parâmetros afins congelados e
estatísticas em inferência, conforme o guia oficial Keras.

Arquitetura comum: RGB → augmentation no treino → escala [-1,1] → MobileNetV2
sem topo → GlobalAveragePooling → Dropout 0,2 → Dense(1, sigmoid). O modelo recebe
pixels [0,255]; não aplicar `preprocess_input` fora dele. A resolução principal é
160×160. A largura da rede permanece 1,0.

## Dataset

O primeiro comando de treino baixa automaticamente o ZIP da
[versão filtrada do tutorial oficial TensorFlow](https://www.tensorflow.org/tutorials/images/transfer_learning),
com 3.000 imagens antes da auditoria. Essa escolha permite uma demonstração
rápida com download menor. **Não se trata do benchmark completo ou da versão
TFDS.** Os termos e as atribuições estão em [`THIRD_PARTY.md`](THIRD_PARTY.md).

O endereço antigo `mledu-datasets` retornou HTTP 403 nesta validação. O downloader
usa a cópia disponível no bucket `tensorflow-1-public/course2`, verificando um
SHA-256 fixado no código (68.606.236 bytes).

O código verifica leitura e duplicatas exatas, cria novas divisões estratificadas
70/15/15 com semente fixa e só depois seleciona os subconjuntos. A e B e C usam
o mesmo manifesto. Cada execução registra hashes do ZIP, das imagens e do manifesto.
Os diretórios `data/` e checkpoints permanecem fora do Git.

## Execução local

**Para a aula, abra o notebook no Google Colab pelo botão acima.** Os controles
aparecem nas próprias células: hipótese A/B/C, pesos que aprendem, mesma foto,
limiar, revelação da classe, matrizes, curvas e custo acumulado. O arquivo é
autocontido e a exploração não inicia treinamento. Prepare o ambiente e as
fotografias antes da apresentação. O [guia da aula](docs/classroom_demo.md)
explica o percurso. A página HTML anterior permanece como material complementar.

Recomendado: Python **3.11 ou 3.12**, ambiente virtual e espaço para dependências,
ZIP extraído e checkpoints. GPU é opcional. No Windows nativo esta configuração
usa CPU; GPU TensorFlow requer ambiente compatível, como Linux/WSL2 ou Colab.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
python -m src.train --config configs/smoke.yaml
```

Linux/macOS: ativar com `source .venv/bin/activate`. Executar os comandos Python
na raiz do projeto. O primeiro uso requer internet para dataset e pesos.

```bash
# Piloto exploratório com dados reais, 3/3/2 épocas
python -m src.train --config configs/pilot.yaml
# Perfil principal para o seminário, até 10/10/5 épocas
python -m src.train --config configs/experiment.yaml
# Regerar gráficos sem treinar
python -m src.visualize --run results/runs/main
```

Cada diretório de execução é imutável por padrão: se já contiver `config.yaml`,
o treino interrompe para impedir mistura de resultados. Para repetir, copie a
configuração e escolha outro `output`. Uma execução finalizada contém `COMPLETE.json`.

## Google Colab

1. Abra o notebook pelo botão **Abrir no Colab** ou envie apenas o `.ipynb` ao Colab.
2. Selecione **Ambiente de execução → Executar tudo**, usando CPU para explorar.
3. Na primeira célula, `BAIXAR_FOTOS = True` obtém cerca de 69 MB da fonte oficial e verifica o hash. Os resultados e o código já estão incorporados.
4. Use os controles em cada etapa. `EXECUTAR_TREINO = False` é o padrão.
5. Se quiser repetir o experimento, ative a célula opcional de treino. Ela instala as dependências em ambiente separado, executa `src.train` e identifica os resultados novos. A instalação e o download de pesos exigem internet e tempo adicional.

Não é necessário copiar a pasta do projeto nem executar `git clone` no notebook.
Para Jupyter local: `pip install -r requirements-notebook.txt`; depois abra o
arquivo. O modo de treino exige uma versão de Python compatível com as
dependências fixadas (a execução registrada usou Python 3.12).

## Configuração

| Campo YAML | Significado |
|---|---|
| `data.max_train`, `max_validation`, `max_test` | Limites por split, estratificados; `null` usa todo o split. |
| `seed`, `deterministic` | Semente e determinismo, com limites entre plataformas. |
| `model.image_size`, `alpha` | Resolução e largura, iguais entre A/B/C. |
| `model.fine_tune_from` | Primeira camada a descongelar em C, excluindo BN. |
| `model.scratch_bn_momentum` | Momentum da BN da base aleatória; não altera B/C. |
| `training.epochs_*`, `learning_rate_*` | Orçamento e LR por etapa. |
| `training.batch_size`, `patience` | Minibatch e paciência por `val_loss`. |
| `output`, `run_kind` | Diretório exclusivo e identificação da natureza da execução. |

O smoke tem 32/16/16 imagens, 96×96 e uma época por etapa. O piloto tem
256/64/128 imagens, 160×160 e 3/3/2 épocas. O perfil principal tem limites
1200/300/450 e 10/10/5 épocas. `null` utiliza todo o pool após deduplicação.
A revisão em `configs/classroom.yaml` permite até 60 épocas em A, com warmup
de 15 e paciência 12; encerrou após 28. O checkpoint de menor `val_loss`
permanece independente da época de parada. B/C usam 3/2 épocas.

## Resultados e artefatos

Consulte [`results/REPORT.md`](results/REPORT.md) para os números desta entrega.
O perfil principal permanece separado dos resultados exploratórios.

![Acurácia de teste](results/figures/test_accuracy.png)
![Custo acumulado](results/figures/training_time.png)

Cada execução salva em `results/runs/<nome>/`:

- `metrics/summary.csv` e `summary.json`: acurácias de treino limpo, validação e teste, precision/recall/F1 de teste, tempos de etapa/acumulados e parâmetros.
- Históricos de loss/acurácia por época, predições por imagem e relatórios por classe.
- `figures/`: curvas, teste, tempo, parâmetros treináveis, matrizes de confusão e tabela, em PNG de 220 DPI.
- Manifesto, configuração, metadados de hardware/versões e hashes de fontes/checkpoints.
- `checkpoints/`: melhores pesos de A/B/C, excluídos do Git.

As cópias pequenas e auditáveis usadas nos slides estão em `results/metrics/` e
`results/figures/`. Para promover outra execução concluída:

```bash
python -m src.publish_results --run results/runs/main
```

Esse comando atualiza o relatório e as figuras compartilháveis. A apresentação
entregue corresponde ao piloto identificado em suas notas. Ao trocar a execução,
atualize também o slide de resultados e suas notas com os novos valores.

## Como interpretar

O tempo de `fit` inclui treino, validação, tracing e checkpoints. Não inclui
pré-treinamento do ImageNet ou preparação dos dados. C acumula B e sua etapa
adicional. Parâmetros treináveis medem o que o otimizador atualiza, sem representar
diretamente FLOPs ou custo de inferência. Acurácia de treino da tabela usa
inferência limpa; as curvas de treino usam augmentation e dropout.

Uma execução curta e com uma única semente **não estabelece superioridade geral**.
A pode estar muito longe da convergência. O conjunto é próximo do ImageNet e pode
conter quase duplicatas não identificadas. Não medimos domain shift ou
transferência negativa neste único caso. O protocolo completo e propostas de
extensão estão em [`docs/methodology.md`](docs/methodology.md).

## Estrutura e publicação

`src/` contém toda a lógica. `configs/` contém os perfis. `tests/` verifica
divisões sem vazamento, métricas, congelamento da base, atualização parcial e BN.
`.github/workflows/tests.yml` executa esses testes sem download de dados ou pesos.
`presentation/` contém slides, roteiro, fontes bibliográficas e código-fonte do deck.
O registro da validação executada e os limites do teste do notebook estão em
[`docs/validation.md`](docs/validation.md). O gerador de slides usa o runtime
de autoria `@oai/artifact-tool`, separado das dependências do experimento.
Seu roteiro corresponde ao piloto entregue e bloqueia outros tamanhos/orçamentos
até a atualização explícita da narrativa. O PPTX final pode ser editado normalmente
no PowerPoint, sem esse runtime.

Repositório público: [rafaelsilvabr/transfer-learning-seminar](https://github.com/rafaelsilvabr/transfer-learning-seminar).
O pacote público contém código, notebook, apresentação e resultados auditados.
Fotografias, credenciais, ambiente virtual e checkpoints ficam fora dele.

## Referências

- Iman, Arabnia e Rasheed (2023). *A Review of Deep Transfer Learning and Recent Advancements*. [DOI](https://doi.org/10.3390/technologies11020040).
- Zhao et al. (2024). *A comparison review of transfer learning and self-supervised learning*. [DOI](https://doi.org/10.1016/j.eswa.2023.122807).
- Plested, Phiri e Gedeon (2026). *Deep transfer learning for image classification: a survey*. [DOI](https://doi.org/10.1007/s10462-026-11491-z).
- Pan e Yang (2010). *A Survey on Transfer Learning*. [DOI](https://doi.org/10.1109/TKDE.2009.191).
- Sandler et al. (2018). *MobileNetV2: Inverted Residuals and Linear Bottlenecks*. [CVF](https://openaccess.thecvf.com/content_cvpr_2018/papers/Sandler_MobileNetV2_Inverted_Residuals_CVPR_2018_paper.pdf).
- [Guia de transferência Keras](https://keras.io/guides/transfer_learning/) e [MobileNetV2](https://keras.io/api/applications/mobilenet/).

Datas, autores, acesso e distinção entre preprints e publicações estão documentados
em [`docs/bibliography_verification.md`](docs/bibliography_verification.md).

## Licença

MIT para o código e material autoral. Dados, pesos e publicações mantêm os
termos das respectivas fontes. Consulte [`LICENSE`](LICENSE) e
[`THIRD_PARTY.md`](THIRD_PARTY.md).
