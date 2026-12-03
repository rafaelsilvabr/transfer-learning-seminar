# Transfer Learning: da teoria à prática

Um guia em português para aprender a reutilizar redes neurais pré-treinadas,
entender os fundamentos matemáticos e experimentar com código em
**Python, TensorFlow e Keras**.

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rafaelsilvabr/transfer-learning-seminar/blob/main/notebooks/transfer_learning_demo.ipynb)

O material parte da intuição e avança até a implementação. O laboratório compara
três formas de classificar gatos e cães com MobileNetV2: treinamento do zero,
extração de características e ajuste fino. Você pode explorar imagens, predições,
curvas e custos antes de executar qualquer treinamento.

## Comece aqui

1. **Entenda a ideia:** leia o [guia de aprendizado](docs/learning-guide.md), com exemplos e uma comparação dos métodos.
2. **Experimente:** abra o [notebook no Colab](https://colab.research.google.com/github/rafaelsilvabr/transfer-learning-seminar/blob/main/notebooks/transfer_learning_demo.ipynb) e selecione **Ambiente de execução → Executar tudo**.
3. **Aprofunde:** estude a [fundamentação matemática](docs/mathematical_foundations.md), do conceito de domínio e tarefa à otimização e à generalização.
4. **Implemente e investigue:** siga o [guia de execução](docs/execution.md) e consulte o [protocolo experimental](docs/methodology.md).

Para a parte prática, é útil conhecer Python, divisão entre treino/validação/teste
e o funcionamento básico de uma rede neural. A parte matemática usa álgebra
linear, derivadas e probabilidade. O guia introdutório pode ser lido sem executar código.

## O que é Transfer Learning?

Transfer Learning é reutilizar conhecimento aprendido em um domínio ou tarefa
de origem para ajudar no aprendizado de um domínio ou tarefa de destino
([Pan e Yang, 2010](https://doi.org/10.1109/TKDE.2009.191)).
Em uma rede neural, isso pode significar aproveitar uma base pré-treinada,
substituir sua saída e aprender a nova tarefa com menos parâmetros ajustáveis.

```text
Origem: muitas imagens → base aprende representações
                              ↓ reutilização dos pesos
Destino: novas imagens → base pré-treinada → nova cabeça → nova previsão
```

Por exemplo, uma rede treinada no ImageNet pode fornecer características visuais
para um classificador de gatos e cães. Esse é o caso estudado neste repositório.
O ganho depende de quanto as representações da origem ajudam o destino;
transferência também pode prejudicar o desempenho, fenômeno chamado
**transferência negativa**.

## Quais estratégias vamos comparar?

| Estratégia | Ponto de partida | O que aprende no destino? | Principal decisão |
|---|---|---|---|
| **Do zero (A)** | Pesos aleatórios | Base e cabeça | Há dados e orçamento para aprender a representação? |
| **Feature extraction (B)** | Base pré-treinada e nova cabeça | Apenas a cabeça; base congelada | A representação existente já é útil? |
| **Fine-tuning (C)** | Modelo adaptado em B | Cabeça e parte da base | O ajuste da representação melhora a validação? |

Neste laboratório, C continua o melhor checkpoint de B. Seu custo acumulado,
portanto, inclui as duas etapas. Congelar pesos impede sua atualização pelo
otimizador; a imagem continua passando pela base para gerar características.
O [guia de aprendizado](docs/learning-guide.md) explica essa distinção e a relação
com aprendizado supervisionado, semissupervisionado e autossupervisionado.

## Quando a transferência pode ser útil?

- **Poucos rótulos:** reaproveitar uma representação quando anotar exemplos é caro.
- **Dados limitados no destino:** adaptar conhecimento de um conjunto maior e relacionado.
- **Orçamento de adaptação limitado:** começar com uma base pronta e testar primeiro uma cabeça pequena.
- **Mudança de domínio:** investigar se o conhecimento de outra população, ambiente ou região pode ajudar.

O guia apresenta aplicações publicadas em imagens médicas, agricultura, mercado
financeiro e redes móveis, com links para os trabalhos. A ausência completa de
rótulos exige uma estratégia adicional: uma cabeça supervisionada não aprende
pela perda de classificação sem exemplos rotulados.

## Explore no Colab

O notebook é autocontido e usa resultados de uma execução real. A exploração
funciona em CPU e **não inicia treinamento** por padrão.

1. Execute a preparação. Com `BAIXAR_FOTOS = True`, ela obtém cerca de 69 MB de fotografias da fonte oficial e verifica sua integridade.
2. Formule uma hipótese sobre A/B/C e veja quais pesos aprendem em cada estratégia.
3. Compare a mesma imagem nos três modelos e experimente mudar o limiar de decisão.
4. Examine o conjunto inteiro: matrizes de confusão, curvas de aprendizagem e custo acumulado.
5. Se quiser produzir seus próprios resultados, habilite a etapa opcional de treinamento.

Os controles de exploração usam predições registradas; mudar o limiar não treina
a rede. Para entender o que foi medido e os limites da comparação, consulte o
[relatório experimental](results/REPORT.md). Uma execução pequena não determina
qual estratégia será melhor em qualquer problema.

**No VS Code:** selecione o kernel Python e use **Run All / Executar Tudo**.
O modo automático mostra fotos e gráficos diretamente, sem exigir widgets.
Altere os parâmetros das células para explorar outras imagens, limiares e curvas.
Consulte o [guia para VS Code](docs/vscode.md).

## Materiais para consulta

| Material | O que você encontra |
|---|---|
| [Guia de aprendizado](docs/learning-guide.md) | Intuição, motivações, aplicações, comparação dos métodos e exercícios. |
| [Fundamentação matemática](docs/mathematical_foundations.md) | Domínio/tarefa, perda, gradientes, congelamento e hipóteses de generalização. |
| [Notebook interativo](notebooks/transfer_learning_demo.ipynb) | Exploração guiada e treinamento opcional no Colab. |
| [Implementação](src) e [guia de execução](docs/execution.md) | Dados, modelos, treinamento, avaliação e configurações. |
| [Protocolo](docs/methodology.md) e [resultados](results/REPORT.md) | Como comparar estratégias e interpretar as evidências. |
| [Slides ilustrados](presentation/slides.pptx) | Apoio visual para revisar os conceitos. |
| [Bibliografia em BibTeX](presentation/references.bib) | Referências dos fundamentos e das aplicações. |

## Leituras para aprofundar

- **Visão geral:** Pan e Yang (2010), [*A Survey on Transfer Learning*](https://doi.org/10.1109/TKDE.2009.191).
- **Representações:** Yosinski et al. (2014), [*How transferable are features in deep neural networks?*](https://proceedings.neurips.cc/paper_files/paper/2014/hash/532a2f85b6977104bc93f8580abbb330-Abstract.html).
- **Arquitetura do laboratório:** Sandler et al. (2018), [*MobileNetV2: Inverted Residuals and Linear Bottlenecks*](https://openaccess.thecvf.com/content_cvpr_2018/papers/Sandler_MobileNetV2_Inverted_Residuals_CVPR_2018_paper.pdf).
- **Implementação:** [guia oficial Keras](https://keras.io/guides/transfer_learning/) e [tutorial TensorFlow](https://www.tensorflow.org/tutorials/images/transfer_learning).

## Licença

Código e material autoral sob [MIT](LICENSE). Dados, pesos pré-treinados e
publicações seguem os termos de suas fontes; consulte [as atribuições](THIRD_PARTY.md).
