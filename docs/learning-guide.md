# Guia de aprendizado de Transfer Learning

[Início](../README.md) · [Colab](https://colab.research.google.com/github/rafaelsilvabr/transfer-learning-seminar/blob/main/notebooks/transfer_learning_demo.ipynb) · [Fundamentação matemática](mathematical_foundations.md)

## 1. Comece pelo problema

Imagine que você precise identificar uma doença em imagens, mas disponha de
poucos exemplos anotados por especialistas. Treinar uma rede inteira exige
aprender tanto características visuais quanto a decisão específica. Uma
alternativa é partir de uma rede que já aprendeu representações em outro conjunto.

Essa é a ideia da transferência: aproveitar conhecimento da **origem** para
aprender no **destino**. Isso não significa copiar as respostas antigas. Em
classificação de imagens, normalmente substituímos a saída original por uma
**cabeça**, isto é, um classificador adequado às novas classes.

Antes de escolher a técnica, faça três perguntas:

1. Qual conhecimento da origem pode ser útil ao destino?
2. Quantos exemplos rotulados e quanto orçamento de treinamento estão disponíveis?
3. Como verificar na validação se transferir ajudou em relação a uma referência?

Uma definição formal de domínio e tarefa está em [Pan e Yang (2010)](https://doi.org/10.1109/TKDE.2009.191)
e no [complemento matemático](mathematical_foundations.md).

## 2. O que fazemos com a rede?

Separe mentalmente o modelo em duas partes:

```text
imagem → base h(x; θ) → representação → cabeça g(·; φ) → previsão
```

A **base** transforma os pixels em características. A **cabeça** usa essas
características para a tarefa final. No laboratório, a base é MobileNetV2 e a
cabeça produz uma saída sigmoid para distinguir gatos e cães.

| Método | Base | Cabeça | Como interpretar |
|---|---|---|---|
| Treinamento do zero | Começa aleatória e é treinada | Começa aleatória e é treinada | Aprende representação e decisão no destino. |
| Extração de características | Recebe pesos pré-treinados e fica congelada | Nova e treinável | Aprende a decisão sobre uma representação fixa. |
| Ajuste fino | Recebe pesos pré-treinados; parte ou toda ela é treinável | Treinável | Adapta também a representação ao destino. |

**Congelar não interrompe o cálculo.** A base ainda precisa transformar cada
imagem. O otimizador apenas deixa de atualizar seus pesos. No código deste
projeto, a extração é feita durante o treinamento da cabeça, sem armazenar uma
tabela pré-calculada de características.

Uma sequência prática é aprender primeiro a nova cabeça com a base congelada
e depois liberar alguns blocos com uma taxa de aprendizado menor. No laboratório,
esse é o caminho B → C. Veja as orientações de recompilação e o tratamento de
Batch Normalization no [guia Keras](https://keras.io/guides/transfer_learning/).

## 3. Por que reutilizar conhecimento?

**Poucos rótulos.** Aprender somente uma cabeça reduz o número de parâmetros
ajustados com os dados do destino. Isso pode ajudar quando a anotação é limitada,
desde que as características sejam relevantes.

**Custo de adaptação.** Uma base pronta pode acelerar a obtenção de um modelo
útil. O pré-treinamento teve custo: ele é externo à adaptação, não desaparece.

**Conhecimento entre domínios.** Outro conjunto pode conter padrões úteis,
mesmo que a distribuição dos dados seja diferente. A relação entre os domínios
precisa ser avaliada, não presumida.

Representações também se especializam na tarefa de origem. O estudo de
[Yosinski et al. (2014)](https://proceedings.neurips.cc/paper_files/paper/2014/hash/532a2f85b6977104bc93f8580abbb330-Abstract.html)
investiga essa relação entre camadas, especialização e transferibilidade.

## 4. E se não houver rótulos?

Transferência e forma de supervisão descrevem aspectos diferentes do aprendizado.
Uma rede pode ser pré-treinada com rótulos ou com um objetivo autossupervisionado,
e depois ser transferida para outra tarefa.

| Regime | Sinal de aprendizado | Relação com transferência |
|---|---|---|
| Supervisionado | Exemplos com respostas conhecidas | Pode treinar do zero ou adaptar pesos pré-treinados. |
| Semissupervisionado | Exemplos rotulados e não rotulados | Pode combinar transferência com consistência ou pseudorrótulos. |
| Autossupervisionado | Objetivo construído a partir dos próprios dados | Pode aprender uma representação que será transferida depois. |
| Zero-shot | Especificação de classes/tarefas para um modelo compatível | Pode usar conhecimento pré-treinado sem ajustar o modelo com exemplos rotulados do destino. |

O laboratório usa supervisão no destino: a cabeça binária precisa dos rótulos
gato/cão para calcular sua perda. Ausência completa de rótulos não é resolvida
apenas congelando uma base.

Para explorar outros regimes, leia [SimCLR](https://proceedings.mlr.press/v119/chen20j.html)
(representações autossupervisionadas), [FixMatch](https://proceedings.neurips.cc/paper/2020/hash/06964dce9addb1c5cb5d6e3d9838f733-Abstract.html)
(semissupervisão) e [CLIP](https://proceedings.mlr.press/v139/radford21a.html)
(transferência de representações imagem–texto e classificação zero-shot).

## 5. Onde isso aparece na prática?

Os exemplos abaixo são estudos publicados. O notebook implementa apenas
classificação de gatos e cães; as outras aplicações são caminhos de leitura.

| Área | Exemplo de transferência | Trabalho |
|---|---|---|
| Imagens médicas | Reaproveitar representações visuais para classificação de imagens clínicas. | Kermany et al. (2018), [*Identifying Medical Diagnoses and Treatable Diseases by Image-Based Deep Learning*](https://doi.org/10.1016/j.cell.2018.02.010). |
| Agricultura | Adaptar redes pré-treinadas para identificar doenças em folhas. | Mohanty et al. (2016), [*Using Deep Learning for Image-Based Plant Disease Detection*](https://doi.org/10.3389/fpls.2016.01419). |
| Mercado financeiro | Investigar a transferência internacional de CNNs que analisam imagens de séries de preços. | Jiang, Kelly e Xiu (2023), [*(Re-)Imag(in)ing Price Trends*](https://doi.org/10.1111/jofi.13268), seção V.A. |
| Redes móveis | Aproveitar dados de uma cidade para prever tráfego móvel em outra com menos dados, incluindo adaptação de domínio. | Wu et al. (2022), [*Deep Transfer Learning Across Cities for Mobile Traffic Prediction*](https://doi.org/10.1109/TNET.2021.3136707). |

Em cada leitura, identifique a origem, o destino, o conhecimento transferido e
a avaliação utilizada. Mudanças entre hospitais, mercados ou cidades podem
alterar a utilidade das representações.

## 6. Aprenda com o notebook

Abra o [laboratório no Colab](https://colab.research.google.com/github/rafaelsilvabr/transfer-learning-seminar/blob/main/notebooks/transfer_learning_demo.ipynb).
Primeiro explore os resultados registrados; depois decida se quer treinar.

1. **Hipótese:** qual estratégia deve se adaptar com poucos exemplos? Justifique antes de ver as métricas.
2. **Pesos:** observe o diagrama e explique o que muda entre A, B e C.
3. **Predição:** compare a mesma foto e altere o limiar. A saída numérica mudou ou apenas a decisão?
4. **Conjunto:** confronte sua impressão de uma imagem com a matriz de confusão de todo o teste.
5. **Custo:** compare etapa e custo acumulado. Por que C precisa incluir B?

O notebook usa predições reais armazenadas. O controle de limiar não faz nova
inferência ou treinamento. A sigmoid fica entre 0 e 1, mas isso não garante uma
probabilidade calibrada. O limiar usado para calcular as métricas registradas é 0,50.

## 7. Aprofunde com perguntas e experimentos

- **Formalização:** escreva a função do modelo e marque quais parâmetros são otimizados em cada estratégia. Confira a [derivação matemática](mathematical_foundations.md).
- **Quantidade de rótulos:** varie apenas o tamanho do treino, mantenha a validação e reserve o teste. Compare a evolução de A/B/C.
- **Profundidade do ajuste:** teste diferentes pontos de descongelamento e selecione pela validação.
- **Comparação justa:** distinga igual número de épocas, igual tempo e treinamento até convergência. São perguntas diferentes.
- **Generalização:** repita com sementes diferentes e outro domínio antes de afirmar que uma estratégia é superior.

Para executar essas extensões, siga o [guia de execução](execution.md). Consulte o
[protocolo](methodology.md) e o [relatório](../results/REPORT.md) para entender
os controles e as limitações dos resultados disponíveis.
