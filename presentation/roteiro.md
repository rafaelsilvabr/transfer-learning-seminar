# Roteiro oral do seminário

**Público:** doutorado em Ciência da Computação. **Exposição planejada:** 45 minutos, com 37 slides. Perguntas finais ficam além desse tempo. O roteiro inclui pausas e demonstração; precisa de ensaio.

**Progressão:** aplicações (2–7), custo e motivações (8–10), rótulos e métodos (11–12), pergunta e intuição (13–14), intervenção na rede (15), formulação e arquitetura (16–19), otimização (20–25), literatura e teoria (26–28), protocolo (29–30), Colab (31–32), resultados e discussão (33–37).

Todos os slides anteriores permanecem. O slide 15 usa um diagrama editável de blocos e neurônios para visualizar a troca da cabeça e o ajuste parcial. Prepare o notebook antes da aula; download e treinamento opcional ficam fora dos 45 minutos.

Fórmulas no [complemento matemático](../docs/mathematical_foundations.md). Referências em [BibTeX](references.bib).

| Slide | Intervalo | Assunto |
|---|---|---|
| 1 | 00:00–00:45 | Transfer Learning em redes neurais |
| 2 | 00:45–01:30 | Onde a transferência de aprendizado é útil? |
| 3 | 01:30–02:20 | Imagens médicas: classificação de exames |
| 4 | 02:20–03:10 | Agricultura: reconhecimento de doenças em folhas |
| 5 | 03:10–04:10 | Satélites: estimativa de indicadores locais |
| 6 | 04:10–05:10 | Mercado financeiro: transferência entre mercados |
| 7 | 05:10–06:10 | Redes móveis: previsão de tráfego celular |
| 8 | 06:10–06:55 | Custo de aprender representações |
| 9 | 06:55–07:45 | Motivações para Transfer Learning |
| 10 | 07:45–08:45 | Quando a transferência faz sentido? |
| 11 | 08:45–09:45 | Rótulos escassos e ausência de rótulos |
| 12 | 09:45–10:45 | Treinamento do zero e transferência |
| 13 | 10:45–11:30 | Pergunta de pesquisa e percurso |
| 14 | 11:30–13:00 | Intuição: reutilizar uma representação |
| 15 | 13:00–14:20 | O que mudamos na rede neural? |
| 16 | 14:20–15:50 | Domínio, tarefa e transferência |
| 17 | 15:50–17:05 | Representação e classificador |
| 18 | 17:05–18:30 | MobileNetV2 no estudo de caso |
| 19 | 18:30–20:00 | Da probabilidade ao objetivo de treino |
| 20 | 20:00–21:30 | Feature Extraction como otimização restrita |
| 21 | 21:30–23:30 | Geometria da cabeça logística |
| 22 | 23:30–25:30 | Fine-Tuning e espaço de parâmetros |
| 23 | 25:30–26:45 | Congelamento e atualização dos pesos |
| 24 | 26:45–28:30 | Batch Normalization na transferência |
| 25 | 28:30–29:15 | Síntese das três estratégias |
| 26 | 29:15–30:45 | Evidências da literatura |
| 27 | 30:45–32:15 | Domain shift e transferência negativa |
| 28 | 32:15–34:15 | Condições teóricas de adaptação |
| 29 | 34:15–36:00 | Protocolo do experimento |
| 30 | 36:00–36:45 | Implementação e rastreabilidade |
| 31 | 36:45–38:00 | Laboratório interativo no Google Colab |
| 32 | 38:00–39:15 | Limiar de decisão e pesos da rede |
| 33 | 39:15–40:45 | Resultados da execução revisada |
| 34 | 40:45–42:00 | O que as matrizes de confusão mostram |
| 35 | 42:00–43:15 | Custo local e parâmetros treináveis |
| 36 | 43:15–44:00 | Validade e próximos experimentos |
| 37 | 44:00–45:00 | Conclusões e próximos experimentos |

## Slide 1 — Transfer Learning em redes neurais

**Tempo:** 00:00–00:45.

**Ação:** Apresente a pergunta de pesquisa. Aponte gato e cão como classes ilustrativas.

### Fala sugerida

Como ensinar uma rede a resolver um novo problema quando os dados disponíveis são limitados? Podemos começar do zero ou aproveitar conhecimento aprendido anteriormente.

Vamos conhecer aplicações em saúde, agricultura, satélites, mercado financeiro e redes móveis. Depois veremos os mecanismos e sua formulação matemática. A parte final examina um piloto real de classificação de gatos e cães com MobileNetV2, destacando desempenho, custo e limites da comparação.

**Transição:** Vamos começar pelas aplicações.

## Slide 2 — Onde a transferência de aprendizado é útil?

**Tempo:** 00:45–01:30.

**Ação:** Aponte os três cenários da esquerda para a direita. Mantenha a explicação no nível de problemas e dados, sem fórmulas.

### Fala sugerida

Antes de definir o método, vamos olhar para três problemas reais estudados na literatura. Em imagens médicas, queremos aprender com exames que precisam de interpretação especializada. Na agricultura, queremos reconhecer padrões associados a doenças em folhas. Com imagens de satélite, podemos investigar características relacionadas a indicadores socioeconômicos.

Nesses contextos, vale perguntar se uma representação já aprendida pode ajudar uma nova tarefa. A motivação pode envolver rótulos custosos ou supervisão limitada no destino. Isso é uma razão para testar transferência, e não uma garantia de ganho.

As imagens são ilustrações conceituais. Vamos usar trabalhos publicados para entender o que foi efetivamente transferido em cada caso.

**Transição:** O primeiro caso envolve exames de retina.

## Slide 3 — Imagens médicas: classificação de exames

**Tempo:** 01:30–02:20.

**Ação:** Percorra origem, representação e classificação de OCT. Explique OCT uma vez e retome a diferença entre base e decisão.

### Fala sugerida

O primeiro caso envolve imagens de tomografia de coerência óptica da retina, chamadas OCT. A tarefa de destino é classificar esses exames. A origem da representação, porém, pode ser uma grande coleção de imagens naturais.

Kermany e colaboradores, em um artigo da Cell de 2018, utilizaram transferência de uma rede pré-treinada no ImageNet em uma abordagem de análise de imagens médicas. O exemplo mostra uma mudança importante entre a aparência das imagens da origem e a tarefa especializada do destino.

A utilidade está em investigar se as características já aprendidas oferecem um ponto de partida para a nova decisão. A pertinência dessa representação precisa de avaliação no contexto do alvo. O artigo é um exemplo de pesquisa, e seus resultados não equivalem a uma autorização geral de uso clínico.

Guardem essa separação: reutilizamos conhecimento visual, mas a decisão sobre os rótulos do exame precisa ser aprendida e avaliada no destino.

**Transição:** A próxima aplicação envolve folhas de plantas.

## Slide 4 — Agricultura: reconhecimento de doenças em folhas

**Tempo:** 02:20–03:10.

**Ação:** Aponte a mudança de categorias do ImageNet para classes de folhas. Use o contraste entre coleta controlada e imagens externas como preparação para domain shift.

### Fala sugerida

O segundo exemplo é reconhecer categorias de cultura e doença a partir de fotografias de folhas. Mohanty, Hughes e Salathé, em 2016, estudaram esse problema com o conjunto PlantVillage e compararam redes treinadas do zero com transferência de modelos do ImageNet.

Aqui, a hipótese é que padrões visuais aprendidos anteriormente possam apoiar a distinção de classes agrícolas. A nova decisão precisa relacionar as características da folha aos rótulos do conjunto de destino.

Esse trabalho também prepara uma limitação que veremos depois. O desempenho em imagens coletadas sob condições controladas não se manteve no mesmo nível em imagens externas. Iluminação, fundo e condições de aquisição podem mudar a utilidade das características.

Portanto, o caso motiva a transferência e a avaliação no ambiente de uso. Para introduzir o tema, interessa perceber tanto a reutilização de uma CNN quanto a necessidade de verificar se o alvo avaliado representa a aplicação pretendida.

**Transição:** Também podemos usar representações em tarefas com imagens de satélite.

## Slide 5 — Satélites: estimativa de indicadores locais

**Tempo:** 03:10–04:10.

**Ação:** Percorra ImageNet, tarefa intermediária e indicador de destino. Distinga o sinal de luz noturna do indicador que o estudo estima.

### Fala sugerida

O terceiro exemplo mostra que transferir uma representação pode apoiar uma tarefa que nem sequer termina em classificação. Jean e colaboradores, na Science de 2016, usaram imagens de satélite e dados de pesquisas locais para estimar indicadores econômicos, como consumo e bens.

O procedimento parte de uma rede pré-treinada no ImageNet. Uma etapa intermediária aprende a prever a intensidade de luzes noturnas a partir de imagens diurnas. As características resultantes são usadas junto à supervisão disponível nas pesquisas para estimar os indicadores de destino.

A ideia didática é usar uma tarefa com sinal de supervisão disponível para aprender características úteis antes de abordar um alvo com dados mais escassos. As luzes noturnas são uma tarefa intermediária, e não o próprio indicador econômico que queremos estimar.

Esse caso amplia o significado de transferência: reaproveitar uma representação pode conectar tarefas diferentes, incluindo uma etapa final de regressão. Os exemplos não usam todos o mesmo protocolo. O que compartilham é a pergunta sobre como conhecimento anterior pode ajudar o aprendizado no destino.

Os próximos exemplos mostram outras formas de reutilização, em finanças e redes móveis.

**Transição:** No mercado financeiro, a própria série pode ser representada como imagem.

## Slide 6 — Mercado financeiro: transferência entre mercados

**Tempo:** 04:10–05:10.

**Ação:** Percorra ações dos EUA, CNN preservada e outros mercados. Destaque a transferência direta, distinguindo-a do fine-tuning apresentado depois.

### Fala sugerida

Um exemplo financeiro usa a própria representação visual de dados de mercado. Jiang, Kelly e Xiu, no Journal of Finance de 2023, representam históricos de preço e volume de ações como imagens e treinam uma CNN para prever a direção de retornos futuros.

Na análise de transferência internacional, aplicam o modelo estimado com ações dos Estados Unidos a gráficos de outros mercados, sem retreinar seus pesos. O objetivo é investigar a utilidade do conhecimento aprendido onde há mais dados para mercados com amostras locais menores.

Esse caso mostra que transferência não exige sempre ajuste fino. O modelo inteiro pode ser aplicado diretamente ao destino. A comparação com treinamento local permite examinar quando essa reutilização ajuda.

O exemplo é uma investigação empírica com avaliação histórica. A utilidade varia conforme mercado e protocolo. Para o seminário, interessa identificar origem, destino e o fato de que os pesos permanecem fixos nessa etapa.

**Transição:** Em redes móveis, o desafio é transferir padrões de demanda entre cidades.

## Slide 7 — Redes móveis: previsão de tráfego celular

**Tempo:** 05:10–06:10.

**Ação:** Aponte origem rica em dados e destino com poucos dados. Explique que o tráfego é o da rede celular e relacione a previsão ao planejamento de recursos.

### Fala sugerida

Em redes móveis, considere uma cidade com histórico abundante de tráfego celular e outra com poucas observações. Queremos prever a demanda futura na segunda sem depender apenas de seu histórico limitado.

Wu e colaboradores, em um artigo de 2022 da IEEE/ACM Transactions on Networking, propõem o CCTP, uma abordagem de transferência entre cidades para esse problema. O modelo aprende padrões espaciais e temporais na origem e adapta esse conhecimento ao destino.

A adaptação importa porque cidades podem ter distribuições diferentes de tráfego. O estudo inclui alinhamento entre domínios e transferência entre grupos da cidade. O diagrama resume esse processo e não representa a arquitetura completa.

Previsões de demanda podem apoiar planejamento de rede e provisionamento antecipado de serviços. O exemplo se refere a tráfego de comunicação celular. Aqui, os dados já são espaciais e temporais, mostrando que a ideia de reutilizar conhecimento também se estende além da classificação de fotografias.

**Transição:** Agora vamos entender o custo de aprender e adaptar essas representações.

## Slide 8 — Custo de aprender representações

**Tempo:** 06:10–06:55.

**Ação:** Percorra os dois caminhos. Faça uma pausa antes de distinguir custo local e pré-treinamento.

### Fala sugerida

Uma CNN treinada do zero precisa aprender uma representação e uma regra de decisão usando os dados disponíveis. Em um alvo pequeno, muitos parâmetros precisam ser estimados com poucos exemplos. Isso motiva reutilizar pesos obtidos em uma tarefa com supervisão abundante.

O diagrama distingue esses custos. No caminho superior, base e cabeça começam aleatórias. No inferior, a representação já passou por treinamento na origem e recebe adaptação no destino. O custo desse pré-treinamento existiu. Nossos tempos medem apenas a adaptação local.

As revisões de Iman e colaboradores, de 2023, e Zhao e colaboradores, de 2024, situam esse uso de conhecimento anterior em um conjunto mais amplo de métodos. Aqui, o mecanismo estudado é a transferência de parâmetros de uma CNN supervisionada.

Menos parâmetros treináveis podem reduzir o trabalho de otimização, mas a base congelada ainda calcula características. Como usamos augmentation online, repetimos esse cálculo durante o treinamento. Portanto, quantidade de parâmetros e tempo não são grandezas equivalentes.

**Transição:** O próximo slide aprofunda essa questão: pergunta de pesquisa e percurso.

## Slide 9 — Motivações para Transfer Learning

**Tempo:** 06:55–07:45.

**Ação:** Apontar cada restrição e relacionar a um caso inicial: especialista em exames, histórico escasso em uma nova cidade e padrões compartilhados entre tarefas. Não apresentar economia de rótulos como resultado medido no piloto.

### Fala sugerida

A implementação parte de três restrições. Primeiro, obter rótulos pode exigir especialistas, tempo e dinheiro. Isso limita quantos exemplos do destino estão disponíveis para aprender uma representação inteira. Segundo, o orçamento local de treinamento pode ser pequeno. Uma base previamente aprendida oferece um ponto de partida, embora seu custo externo continue existindo. Terceiro, precisamos de padrões úteis ao novo problema.

Esses fatores motivam testar transferência, mas não garantem benefício. Uma origem pouco relacionada pode trazer padrões inadequados. No nosso piloto, poucos exemplos rotulados e orçamento curto motivam começar pela cabeça congelada e avaliar depois o ajuste fino.

**Transição:** A quantidade de rótulos também define o objetivo possível.

## Slide 10 — Quando a transferência faz sentido?

**Tempo:** 07:45–08:45.

**Ação:** Relacionar a imagem RGB da origem ao destino e separar compatibilidade de entrada de igualdade de exemplos. Usar S e T para não confundir origem/destino com os braços A/B/C do piloto.

### Fala sugerida

A referência visual resume três condições favoráveis. Primeiro, origem e destino precisam de entradas ou representações compatíveis. Não precisam conter as mesmas observações; aqui, ambos trabalham com imagens RGB. Segundo, é comum que a origem tenha muito mais dados do que o destino. Isso torna atraente reutilizar o aprendizado anterior, mas a desigualdade no tamanho dos conjuntos não é uma condição universal nem garante benefício.

Terceiro, as características aprendidas devem ser úteis à tarefa de destino. Contornos e texturas podem ajudar a reconhecer gatos e cães; características muito especializadas podem transferir pior. No projeto, isso motiva testar a base fixa antes de liberar parte dela.

Esses critérios orientam uma hipótese. Validação, comparação com treino do zero e teste reservado é que sustentam a avaliação no destino.

**Transição:** Vamos distinguir a quantidade de rótulos disponível.

## Slide 11 — Rótulos escassos e ausência de rótulos

**Tempo:** 08:45–09:45.

**Ação:** Destacar a diferença entre poucos rótulos e nenhum. A tabela apresenta regimes de dados; não são braços adicionais implementados. Reservar detalhes de SimCLR, FixMatch e CLIP para as notas e perguntas.

### Fala sugerida

Convém separar o regime de supervisão do reaproveitamento de conhecimento. Com poucos rótulos no destino, podemos treinar a cabeça de uma representação pronta ou ajustar parte dela. Se há uma pequena parte rotulada e muitos exemplos sem rótulo, métodos semissupervisionados combinam esses grupos e podem ser associados à transferência. FixMatch é um exemplo de consistência e pseudorrótulos.

Sem rótulos no destino, a BCE supervisionada do nosso piloto não pode ser calculada. Auto-supervisão, como SimCLR, aprende representações com objetivos definidos a partir dos próprios dados; isso não fornece automaticamente a decisão gato ou cão. Adaptação de domínio pode usar rótulos da origem e destino não rotulado, sob hipóteses próprias. Zero-shot é outra possibilidade quando o modelo pré-treinado e a descrição das classes são compatíveis, como em CLIP.

Portanto, transferência e tipo de supervisão podem ser combinados. O piloto continua supervisionado no destino.

**Transição:** Vamos comparar as escolhas de treinamento.

## Slide 12 — Treinamento do zero e transferência

**Tempo:** 09:45–10:45.

**Ação:** Ler as linhas como escolhas sobre inicialização e parâmetros atualizados. Destacar flexibilidade versus necessidade de dados e validação; não confundir quantidade de parâmetros treináveis com custo de inferência.

### Fala sugerida

Agora podemos comparar as decisões de treinamento em alto nível. Do zero, base e cabeça começam aleatórias e aprendem no destino. Isso evita depender de uma representação externa, mas aprender tudo com poucos exemplos e poucas atualizações pode ser difícil.

Na extração de características, a base pronta permanece fixa e só a cabeça aprende. Há menos variáveis de otimização e menor capacidade de adaptar a representação. No ajuste fino, continuamos a partir da solução anterior e liberamos também parte da base. Isso aumenta a flexibilidade e exige cuidado com sobreajuste e taxa de aprendizado.

Não há um vencedor universal. A escolha depende de dados rotulados, relação entre domínios e orçamento. O procedimento didático será testar B como referência, liberar parte da base em C e comparar com A sob o protocolo declarado. A formulação matemática a seguir tornará explícitas essas restrições.

**Transição:** Essas escolhas serão descritas como restrições de otimização.

## Slide 13 — Pergunta de pesquisa e percurso

**Tempo:** 10:45–11:30.

**Ação:** Apresente as perguntas orientadoras. Aponte os blocos do percurso sem introduzir símbolos.

### Fala sugerida

Os exemplos levantam duas perguntas: o que uma rede reutiliza e quais evidências mostram que isso ajuda no destino?

O percurso acompanha essas perguntas. Primeiro distinguiremos representação e decisão. Depois formalizaremos domínio e tarefa e examinaremos quais parâmetros podem aprender em cada estratégia. Por fim, conectaremos essas escolhas ao código e aos resultados do piloto.

Guardem a distinção entre reutilizar diretamente e adaptar: os exemplos que acabamos de ver usam mecanismos diferentes.

**Transição:** Vamos visualizar a diferença entre representar e decidir.

## Slide 14 — Intuição: reutilizar uma representação

**Tempo:** 11:30–13:00.

**Ação:** Percorrer os dados da origem, o modelo e a seta de pesos para o destino. Distinguir transferência de parâmetros de transferência dos exemplos. Abrir a rede no slide seguinte.

### Fala sugerida

O primeiro desenho mostra o fluxo geral. Na origem, um modelo aprende com muitos exemplos do ImageNet. Para o destino, usamos a mesma arquitetura de base, inicializada com os pesos já aprendidos, e acrescentamos uma cabeça para gato ou cão. Não estamos copiando as imagens de origem para o pequeno conjunto do destino.

O que passa entre os modelos são parâmetros que codificam uma representação. A adaptação usa os rótulos do destino: podemos manter a base fixa e aprender só a cabeça, ou ajustar também parte da base. A seta descreve a transferência de parâmetros adotada neste projeto; a literatura inclui outras formas de transferência.

O conhecimento anterior oferece um ponto de partida, mas sua utilidade precisa ser avaliada na nova tarefa. O próximo desenho abre essa base em blocos para mostrar a intervenção na rede.

**Transição:** Vamos abrir a representação em blocos para visualizar a troca da cabeça.

## Slide 15 — O que mudamos na rede neural?

**Tempo:** 13:00–14:20.

**Ação:** Percorrer a linha da origem e apontar a cabeça omitida. Depois comparar as linhas B/C: cinza é fixo no destino, azul é ajustável. Explicar que o número de círculos não corresponde a neurônios ou camadas reais.

### Fala sugerida

O desenho é esquemático. Cada coluna resume uma etapa da representação, e não uma camada literal da MobileNetV2. A rede de origem tinha uma cabeça para mil classes. Na implementação carregamos a base com include_top=False: conceitualmente deixamos essa cabeça de fora e conectamos uma cabeça nova para gato ou cão.

Em B, a representação pré-treinada permanece fixa. Apenas os pesos e o viés da nova cabeça aprendem com os exemplos rotulados do destino. Mesmo congelada, a base continua calculando características a cada imagem.

Em C, começamos no melhor checkpoint de B e liberamos as convoluções dos blocos superiores a partir de block_13_expand, além da cabeça. A taxa de aprendizado é menor e o otimizador é novo. Todas as Batch Normalization continuam fixas, inclusive nos blocos superiores.

Agora o que chamamos de transferência fica visível: preservamos conhecimento na base, substituímos a decisão original e escolhemos quanto da representação poderá ser adaptado.

**Transição:** Agora formalizamos origem, destino e parâmetros.

## Slide 16 — Domínio, tarefa e transferência

**Tempo:** 14:20–15:50.

**Ação:** Leia cada símbolo uma única vez. Aponte as categorias e depois a tarefa binária.

### Fala sugerida

Agora vamos dar nomes precisos às distinções que acabamos de visualizar. Na formulação de Pan e Yang, distinguimos domínio e tarefa. O domínio D reúne o espaço de entradas X e a distribuição marginal P de X. A tarefa T reúne os rótulos Y e a relação preditiva que desejamos aprender, representada aqui por P de Y dado X.

Os índices S e T indicam origem e destino. Há transferência quando usamos conhecimento da origem para melhorar o aprendizado no destino, com diferenças de domínio, tarefa ou ambos. A amostra finita de treinamento é outra entidade: são n pares de entrada e rótulo observados do destino.

No nosso caso, a origem é a classificação multiclasse do ImageNet. O destino é a classificação binária de gatos e cães. A troca do espaço de rótulos já caracteriza uma mudança de tarefa. Não precisamos presumir que o único fenômeno é uma mudança na marginal das imagens.

A figura mostra categorias naturais apenas como apoio conceitual. Ela não contém amostras do ImageNet. A informação transferida está nos parâmetros da base. A nova cabeça aprende a decisão binária usando os rótulos disponíveis no destino.

Essa separação é importante porque resultados teóricos para adaptação com o mesmo espaço de rótulos não se aplicam automaticamente à troca de uma cabeça multiclasse por uma binária.

**Transição:** O próximo slide aprofunda essa questão: representação e classificador.

## Slide 17 — Representação e classificador

**Tempo:** 15:50–17:05.

**Ação:** Associe theta à base e phi à cabeça. Explique dimensão e limiar junto às equações.

### Fala sugerida

Escrevemos a representação como z igual a h de x com parâmetros theta. Após a média global, a MobileNetV2 de largura um produz um vetor com mil duzentas e oitenta componentes. A cabeça usa pesos w e viés b, agrupados em phi.

A probabilidade de cão é a sigmoid de w transposto z mais b. Isso corresponde a regressão logística sobre as características produzidas pela base. A decisão usa o limiar zero vírgula cinco. A cabeça tem mil duzentos e oitenta pesos e um viés.

A ilustração de bordas, texturas e partes ajuda a imaginar uma representação distribuída. Ela não mostra ativações medidas. Yosinski e colaboradores estudaram empiricamente como a transferibilidade varia entre camadas. Sandler e colaboradores fundamentam a arquitetura MobileNetV2 usada aqui.

Na inferência, essa composição é determinística. Durante o treinamento, augmentation e dropout introduzem aleatoriedade, que vamos tratar explicitamente nas notas matemáticas.

**Transição:** O próximo slide aprofunda essa questão: mobilenetv2 no estudo de caso.

## Slide 18 — MobileNetV2 no estudo de caso

**Tempo:** 17:05–18:30.

**Ação:** Percorra o bloco da esquerda para a direita. Depois aponte a separação base/cabeça. Não enumere cada camada da rede.

### Fala sugerida

Já localizamos a base e a cabeça. Agora podemos especializar essa decomposição na arquitetura usada. MobileNetV2 organiza parte importante da computação em blocos com expansão por convolução um por um, uma convolução depthwise e uma projeção linear um por um.

A expansão aumenta o número de canais no interior do bloco. A operação depthwise aplica filtros espaciais separadamente por canal. A projeção combina canais e retorna a um espaço mais estreito. A conexão residual existe quando as dimensões e o stride permitem. O diagrama simplifica esses componentes e omite detalhes de normalização e ativação para mostrar o fluxo principal.

Essa estrutura fundamenta o nome residual invertido e gargalo linear no artigo de Sandler e colaboradores. Não precisamos derivar todos os blocos para compreender a transferência. Precisamos identificar onde termina a representação reutilizada e onde começa a decisão do destino.

No projeto, removemos o classificador original do ImageNet. Após a base, uma média global produz mil duzentas e oitenta características. Aplicamos dropout no treinamento e uma camada densa com sigmoid. A entrada RGB tem cento e sessenta pixels por lado e o modelo a reescala para o intervalo de menos um a um.

Assim, a notação anterior corresponde diretamente a partes do código. Theta reúne a base convolucional. Phi reúne os pesos e o viés da cabeça binária.

**Transição:** Precisamos definir como o modelo aprende com os rótulos.

## Slide 19 — Da probabilidade ao objetivo de treino

**Tempo:** 18:30–20:00.

**Ação:** Comece pelo exemplo y=1 antes de ler a fórmula geral. Pause entre a perda de uma imagem e a média da amostra.

### Fala sugerida

O classificador produz uma probabilidade, mas ainda precisamos definir o que significa aprender. Para uma imagem rotulada como cão, desejamos alta probabilidade de cão. Para uma imagem de gato, desejamos baixa probabilidade de cão.

A entropia cruzada binária expressa essa preferência. Se o rótulo é um, a perda se reduz ao negativo do logaritmo de p. Se o rótulo é zero, a perda usa o negativo do logaritmo de um menos p. Uma previsão confiante e errada recebe uma penalização elevada.

Vejam o exemplo de um cão. Atribuir probabilidade zero vírgula nove produz uma perda próxima de zero vírgula onze. Atribuir zero vírgula um produz uma perda próxima de dois vírgula trinta. São exemplos calculados da função de perda, sem relação com predições específicas do piloto.

O risco empírico é a média dessas perdas nos exemplos de treinamento. R com chapéu indica que usamos uma amostra finita. Em cada estratégia, mudaremos quais parâmetros podem diminuir esse mesmo tipo de objetivo.

Na execução, augmentation e dropout tornam o treinamento estocástico. A versão completa do objetivo inclui uma expectativa sobre essas transformações. A fórmula projetada mostra a forma básica para facilitar a leitura. Ela não inclui uma penalização adicional de proximidade aos pesos de origem. Depois vamos distinguir essa perda de treinamento da acurácia e do risco de erro no teste.

**Transição:** Com esse objetivo, quais parâmetros permitimos ajustar?

## Slide 20 — Feature Extraction como otimização restrita

**Tempo:** 20:00–21:30.

**Ação:** Leia “minimizar em phi”. Aponte a base azul e a cabeça laranja. Reserve uma pausa para a convexidade.

### Fala sugerida

Com a perda definida, podemos localizar o aprendizado em B. O diagrama mostra o mesmo processamento da imagem, mas agora a restrição aparece no objetivo matemático.

Em B, os parâmetros theta recebem o valor pré-treinado theta S e ficam fixos. O problema passa a minimizar o risco apenas em phi. A restrição está no conjunto de variáveis que o otimizador pode atualizar. O gradiente em relação a theta pode existir, mas a atualização de theta é zero.

A restrição também muda a geometria do problema. No próximo slide vamos derivar por que a cabeça afim com BCE tem um objetivo convexo quando a representação está fixa.

Essa propriedade não assegura convergência de um treinamento curto nem boa generalização. No código usamos Adam, augmentation e dropout. A expressão do slide mostra a forma básica do objetivo. A expectativa sobre essas transformações aparece no complemento.

O diagrama conserva o forward pass pela base azul. Apenas os mil duzentos e oitenta e um parâmetros da cabeça laranja recebem atualizações.

**Transição:** Vamos examinar a geometria da cabeça que acabamos de treinar.

## Slide 21 — Geometria da cabeça logística

**Tempo:** 21:30–23:30.

**Ação:** Revele a lógica verbalmente: características fixas, gradiente, Hessiana, soma de quadrados. Reserve 20 segundos para acompanhar a última linha.

### Fala sugerida

A estratégia B permite uma observação matemática útil. Se a base permanece fixa, cada imagem fornece um vetor de características que não depende dos parâmetros da cabeça. Acrescentamos uma coordenada constante a esse vetor para incorporar o viés.

Chamemos esse vetor aumentado de v e os parâmetros da cabeça de q. O escore passa a ser q transposto v. Ao derivar a entropia cruzada em relação a q, aparece o erro p menos y multiplicando o vetor de características.

A segunda derivada é uma soma de produtos externos v vezes v transposto, ponderados por p vezes um menos p. Cada peso é não negativo. Para verificar que a Hessiana é positiva semidefinida, tomamos qualquer direção r: a forma quadrática vira uma soma de quadrados com coeficientes não negativos.

Isso demonstra convexidade na cabeça afim. Não afirma convexidade da CNN inteira nem assegura um minimizador finito único. Se houver separabilidade sem regularização, o ínfimo pode ser aproximado com pesos crescentes. E três épocas de Adam não constituem uma prova de convergência.

Com dropout e augmentation independentes da cabeça, podemos condicionar às características aleatórias. A perda continua convexa em q para cada realização, e a expectativa preserva essa propriedade. Ao liberar a base no ajuste fino, as características passam a depender de parâmetros que também aprendem. A garantia anterior deixa de caracterizar o problema conjunto.

O propósito da derivação é explicar uma diferença estrutural entre as estratégias. Generalização continuará dependendo dos dados e da avaliação.

**Transição:** O que muda quando a representação também pode aprender?

## Slide 22 — Fine-Tuning e espaço de parâmetros

**Tempo:** 23:30–25:30.

**Ação:** Compare as linhas B e C por coluna. Leia a inicialização e explique o novo Adam.

### Fala sugerida

Para descrever C, separamos theta em dois grupos. Theta um reúne a região que permanece fixa. Theta dois reúne as convoluções superiores que liberamos para adaptação. Agora minimizamos o risco em theta dois e phi, mantendo theta um no valor de origem.

A inicialização é essencial: C começa com a base de B e com a cabeça do melhor checkpoint de B. Como B não alterou a base, theta dois ainda contém os pesos de origem. Já phi contém aprendizado do destino. C é uma continuação e seu custo acumulado inclui B.

No diagrama, compare as colunas. Os blocos superiores passam de azul para laranja. O limite implementado é block_13_expand, com Batch Normalization excluída do descongelamento. Essa escolha é um hiperparâmetro do protocolo, sem pretensão de ser universal.

Depois da mudança, recompilamos o modelo com um novo Adam. A taxa passa de dez elevado a menos três para dez elevado a menos cinco, cem vezes menor. O novo otimizador reinicia seus momentos, mas os pesos continuam do checkpoint.

Matematicamente, uma máscara pode restringir a direção de atualização às coordenadas liberadas. Para Adam, essa direção incorpora momentos e escala adaptativa. Não devemos representar a implementação como se fosse simplesmente descida de gradiente sem esses termos.

O ajuste fino amplia a liberdade de adaptação e pode também ajustar ruído do treinamento. Selecionamos o checkpoint pela validação. A melhoria no teste permanece uma questão empírica.

**Transição:** O próximo slide aprofunda essa questão: congelamento e atualização dos pesos.

## Slide 23 — Congelamento e atualização dos pesos

**Tempo:** 25:30–26:45.

**Ação:** Associe cada zero e um da máscara aos blocos do diagrama anterior. Diferencie pesos do modelo e estados do otimizador.

### Fala sugerida

Podemos expressar o congelamento por uma máscara sobre as coordenadas do vetor de parâmetros. Uma coordenada com máscara zero permanece fixa. Uma coordenada com máscara um pode receber a direção de atualização calculada pelo otimizador.

Essa distinção responde a uma confusão frequente: congelar não exige que a derivada matemática da perda naquela variável seja zero. O protocolo restringe sua atualização. Os gradientes ainda podem atravessar operações fixas e alcançar parâmetros treináveis em outra parte da composição.

No experimento usamos Adam. Por isso, u na equação representa uma direção que inclui momentos e escala adaptativa, e não simplesmente o gradiente cru de uma iteração de SGD. A máscara é uma descrição matemática. Na implementação, Keras exclui as variáveis congeladas do conjunto atualizado.

Em B, só a cabeça está liberada. Em C, liberamos também convoluções superiores e recompilamos com um novo Adam. A taxa cai cem vezes. Os pesos continuam do checkpoint, enquanto os estados do novo otimizador começam novamente.

A taxa menor é uma escolha conservadora para adaptar representações úteis. Ela não elimina sobreajuste nem garante melhoria de teste. O número de camadas liberadas e a taxa são escolhas que precisamos avaliar na validação, preservando o teste para a comparação final.

**Transição:** O próximo slide aprofunda essa questão: batch normalization na transferência.

## Slide 24 — Batch Normalization na transferência

**Tempo:** 26:45–28:30.

**Ação:** Contrastar a BN fixa em B/C com a adaptação das estatísticas em A. Mostrar no notebook o diagnóstico histórico, sem trocar o teste para modo de treino.

### Fala sugerida

Em B e C, mantemos a normalização aprendida no ImageNet: médias, variâncias e parâmetros afins permanecem fixos. Isso evita substituir essas estatísticas por estimativas de um destino pequeno. As convoluções liberadas de C continuam recebendo gradientes.

Em A, a BN precisa aprender suas próprias estatísticas. O piloto original, com três épocas e momentum 0,999, terminou com representação praticamente constante na inferência. Na revisão, usamos momentum 0,9 e ampliamos o orçamento de treino. A validação registra a dispersão das saídas e escolhe o checkpoint pela perda.

A avaliação continua em inferência. Usar training=True no teste alteraria o procedimento e não corrigiria a estimativa de generalização.

## Slide 25 — Síntese das três estratégias

**Tempo:** 28:30–29:15.

**Ação:** Leia a tabela por colunas. Pergunte à turma de onde vêm os pesos iniciais de C e retome a resposta no custo acumulado.

### Fala sugerida

A tabela reúne as estratégias do experimento. A treina base e cabeça a partir de pesos aleatórios. B mantém a base do ImageNet e treina apenas a cabeça. C continua o checkpoint de B e libera também parte da base.

A arquitetura de inferência é comum, mas a história de otimização difere. O custo acumulado de C inclui B. A também usa outra política de Batch Normalization. Portanto, comparamos protocolos completos sob o orçamento descrito. Essas diferenças precisam acompanhar a interpretação dos resultados.

**Transição:** Que evidências publicadas orientam essas escolhas?

## Slide 26 — Evidências da literatura

**Tempo:** 29:15–30:45.

**Ação:** Selecione uma contribuição por trabalho e ligue-a à decisão experimental correspondente.

### Fala sugerida

Três trabalhos ajudam a transformar a intuição em decisões de protocolo. Yosinski e colaboradores, em 2014, identificam especialização e coadaptação como fatores que afetam a transferência entre camadas. Isso motiva validar onde cortar ou descongelar a rede.

Kornblith e colaboradores, no CVPR de 2019, examinam a relação entre desempenho no ImageNet e transferência. A configuração de treinamento importa. Uma melhoria na tarefa de origem não funciona como garantia universal de melhoria no destino.

A revisão de Plested, Phiri e Gedeon, publicada em 2026, organiza a escolha dos métodos em função das características da origem e do alvo. Isso sustenta começar com uma cabeça simples e explorar adaptação usando a validação, considerando tamanho e similaridade do alvo.

As implicações na última coluna são escolhas do nosso projeto informadas por essas evidências. Os trabalhos não validam automaticamente nosso bloco de corte nem demonstram que C deva vencer B.

**Transição:** O próximo slide aprofunda essa questão: domain shift e transferência negativa.

## Slide 27 — Domain shift e transferência negativa

**Tempo:** 30:45–32:15.

**Ação:** Defina primeiro risco de erro. Leia o sinal de delta. Indique que a térmica é simulada.

### Fala sugerida

Precisamos distinguir a perda usada para treinar da métrica usada para avaliar. Aqui, R T de g é a probabilidade de erro do classificador no destino. É um risco populacional de classificação. O conjunto de teste fornece apenas uma estimativa desse risco.

Definimos transferência negativa quando o risco do método com transferência supera o risco de um referencial sem transferência, sob uma comparação adequada. O delta positivo expressa piora. É necessário explicitar orçamento, métrica e variabilidade.

A sequência de imagens ilustra mudanças na aparência da entrada. A imagem térmica é simulada. Não executamos um experimento nessas modalidades e a figura não demonstra falha do modelo.

No próximo slide, vamos examinar uma perspectiva teórica para entender por que a similaridade e a compatibilidade das tarefas precisam entrar nessa análise.

**Transição:** O próximo slide aprofunda essa questão: condições teóricas de adaptação.

## Slide 28 — Condições teóricas de adaptação

**Tempo:** 32:15–34:15.

**Ação:** Leia um termo por vez e explique seu papel. Reserve 25 segundos para a turma localizar as hipóteses e a limitação do caso ImageNet.

### Fala sugerida

A definição de risco permite formular uma pergunta teórica: em que condições um classificador aprendido na origem pode apresentar baixo erro no destino? Uma resposta clássica aparece no trabalho de Ben-David e colaboradores.

A desigualdade projetada usa riscos populacionais em classificação binária. Ela exige espaços comuns de entrada e rótulo e uma classe de hipóteses definida. O erro no destino é limitado pelo erro de origem, por uma divergência entre distribuições percebida pela classe e por um termo de compatibilidade.

O termo de divergência verifica quanto pode mudar a discordância entre pares de classificadores quando passamos de um domínio ao outro. Lambda representa o menor erro conjunto que uma única hipótese da classe consegue obter nos dois domínios.

Se não houver uma hipótese que funcione bem em ambos, aproximar apenas as distribuições pode ser insuficiente. O limite deixa explícito por que similaridade das entradas, isoladamente, não resolve toda a questão.

Façamos uma pausa para reconhecer as hipóteses. A origem do nosso experimento tem classificação multiclasse e o destino tem uma cabeça binária. Não podemos aplicar diretamente esse limite sem alinhar os espaços de rótulo. Também não estimamos sua divergência nem lambda.

A expressão é a forma populacional. Um limite baseado em amostras requer termos adicionais de complexidade e confiança. O papel desse slide é oferecer uma perspectiva teórica para discutir condições, sem apresentar uma certificação do modelo. As definições completas dos termos estão no complemento matemático.

**Transição:** Vamos conectar essas condições a um protocolo concreto.

## Slide 29 — Protocolo do experimento

**Tempo:** 34:15–36:00.

**Ação:** Distinguir épocas máximas, épocas executadas e checkpoint escolhido. Ressaltar que o teste foi reutilizado nesta revisão exploratória.

### Fala sugerida

Preservamos os mesmos subconjuntos: 256 imagens de treino, 64 de validação e 128 de teste, com uma semente. O treino de A permite até 60 épocas, com BN de momentum 0,9. A parada começa a monitorar após 15 épocas e tem paciência de 12. Foram executadas 28 épocas; o checkpoint de menor perda de validação é o da época 6. B e C executaram 3 e 2 épocas.

Os orçamentos são diferentes. O objetivo desta revisão é corrigir a referência de A, não comparar sob custo igual. Checkpoints são escolhidos na validação, e o teste é avaliado depois de encerrar as três etapas.

O teste já havia sido inspecionado no piloto original. A revisão continua exploratória e não substitui uma avaliação final independente.

## Slide 30 — Implementação e rastreabilidade

**Tempo:** 36:00–36:45.

**Ação:** Percorra configuração, manifesto e checkpoint pai. Relacione cada registro à decisão que ele permite auditar.

### Fala sugerida

O código precisa registrar as decisões do protocolo. Em B, carregamos ImageNet, congelamos e compilamos. Em C, carregamos B, liberamos o topo e recompilamos com novo Adam.

A configuração, as versões e o hardware identificam o ambiente. O manifesto e os hashes identificam os dados e suas divisões. O hash do checkpoint pai conecta C a B.

A validação escolhe o checkpoint. O teste usa os mesmos exemplos para os três modelos e permanece reservado para o final. Esses registros permitem auditar a execução, respeitando as limitações de reprodução entre dispositivos e versões.

**Transição:** Vamos examinar essas escolhas no notebook antes de interpretar o conjunto.

## Slide 31 — Laboratório interativo no Google Colab

**Tempo:** 36:45–38:00.

**Ação:** Antes da aula, executar as células e confirmar as fotografias. Abrir o notebook neste slide; registrar uma hipótese e alternar os pesos aprendidos. Reservar a escolha da imagem para o próximo slide.

### Fala sugerida

Vamos abrir o notebook já preparado no Colab. A turma começa com uma hipótese: qual estratégia deve adaptar-se mais rapidamente com poucos rótulos? Registro uma escolha antes de mostrar os resultados.

O controle A, B ou C mostra quais pesos aprendem. Depois escolho uma única imagem, comum aos três checkpoints. Antes de revelar a classe, comparamos as saídas e explicamos uma eventual discordância. Essa escolha é um exemplo para discussão; as conclusões vêm do conjunto de teste.

A exploração consulta o resultado revisado. Um treinamento novo é opcional e fica identificado separadamente. Para esta apresentação, o ambiente e as fotografias já estão preparados.

## Slide 32 — Limiar de decisão e pesos da rede

**Tempo:** 38:00–39:15.

**Ação:** No notebook, escolher a mesma imagem, mover o limiar de 0,50 para outro valor e revelar a classe. Voltar a 0,50. Nos próximos slides, usar as tabelas e os controles do conjunto como apoio à explicação.

### Fala sugerida

A saída sigmoid representa o escore para cão. O limiar transforma esse número em uma decisão binária. Vou mover o controle mantendo a imagem e o checkpoint: a decisão pode mudar, embora nenhum peso tenha sido atualizado.

Agora revelamos a classe real. Isso permite discutir acertos e erros do exemplo, mas não escolher um limiar com base no teste. As métricas arquivadas usam sempre zero vírgula cinco. Uma política diferente precisa ser escolhida na validação e avaliada depois em dados reservados.

Há duas mudanças distintas: ajustar pesos muda a função que produz o escore; ajustar o limiar muda a regra aplicada ao escore. Também não devemos ler a sigmoid como probabilidade necessariamente calibrada.

**Transição:** A imagem ajuda a formular perguntas; o conjunto permite comparar os resultados.

## Slide 33 — Resultados da execução revisada

**Tempo:** 39:15–40:45.

**Ação:** Comparar com o piloto preservado no diagnóstico do notebook. Separar diversidade de saídas, acertos e condições de treinamento.

### Fala sugerida

Os três checkpoints foram avaliados nas mesmas 128 imagens. A acertou 64, com acurácia de 50,0 por cento; B acertou 118 e C acertou 121.

No piloto original, A produzia exatamente 0,498310387 em todas as imagens. Agora suas saídas vão de 0,2763 a 0,8877, com 128 valores distintos. Isso resolve a saída constante; a acurácia informa se a variação corresponde a decisões corretas.

O resultado de A usa mais épocas e outra política de atualização das estatísticas de BN. Uma execução, com teste reutilizado, não permite atribuir toda a diferença ao pré-treinamento nem estabelecer superioridade geral.

## Slide 34 — O que as matrizes de confusão mostram

**Tempo:** 40:45–42:00.

**Ação:** Ler uma linha e uma coluna. Verificar no notebook a mesma imagem nos três modelos.

### Fala sugerida

As matrizes mostram as contagens por classe. A acertou 64 de 128; B, 118; e C, 121. A decisão continua usando limiar 0,5 e cão como positivo.

A matriz de A revisado deve ser lida como resultado do checkpoint escolhido pela validação, não como um ajuste de limiar feito no teste. As predições individuais permitem verificar quais imagens cada estratégia acertou. Contagens agregadas, sozinhas, não revelam o pareamento dos erros.

A comparação é descritiva para esta execução. O teste já inspecionado e uma única semente limitam a interpretação.

## Slide 35 — Custo local e parâmetros treináveis

**Tempo:** 42:00–43:15.

**Ação:** Explicar por que A tem um orçamento maior e por que C acumula B. Não interpretar a razão de tempos como benchmark universal.

### Fala sugerida

O tempo local de fit foi 389,0 segundos em A e 16,7 em B. C acrescentou 13,3 depois de B, acumulando 30,1 segundos.

Os tempos incluem validação, diagnóstico de dispersão, tracing e gravação de checkpoints. Download, pré-treinamento externo e avaliação final ficam fora. Os orçamentos de épocas diferem, e esta não é uma medição repetida sob carga isolada.

A comparação descreve o custo para obter estes checkpoints. Parâmetros treináveis e tempo medem coisas diferentes; a base congelada continua calculando características.

## Slide 36 — Validade e próximos experimentos

**Tempo:** 43:15–44:00.

**Ação:** Destaque uma limitação da otimização e uma da generalização. Evite abrir um debate longo antes da conclusão.

### Fala sugerida

A revisão corrige a saída constante de A, mas mantém limitações: poucos dados rotulados, uma semente, orçamentos diferentes e políticas distintas de BN. O teste foi reutilizado após o diagnóstico e não representa uma avaliação final intocada.

O próximo estudo deve definir o orçamento comparativo, repetir sementes e reservar uma nova avaliação independente. Também devemos variar o tamanho do treino mantendo os critérios de seleção explícitos e testar destinos mais distantes do ImageNet.

## Slide 37 — Conclusões e próximos experimentos

**Tempo:** 44:00–45:00.

**Ação:** Retome as perguntas de pesquisa do slide 13. Encerre aos 45 minutos e abra a discussão.

### Fala sugerida

Retomando a pergunta inicial, o que transferimos são parâmetros de uma representação aprendida, e seu benefício depende da tarefa de destino. Na extração, ajustamos uma decisão sobre a base fixa. No ajuste fino, também liberamos parte da representação.

A matemática identificou as variáveis de cada estratégia e as condições de alguns argumentos teóricos. A literatura motivou decisões que precisam ser validadas no alvo. O experimento tornou essas decisões concretas e registrou resultados exploratórios, diagnóstico da BN e custos acumulados.

A conclusão é condicional ao protocolo e aos dados. O material acompanha código, predições, bibliografia e derivações para permitir examinar as escolhas e ampliar o estudo. Obrigado.

## Perguntas prováveis e respostas

**Congelar implica gradiente zero?** A restrição impõe atualização zero nas variáveis congeladas. A derivada da função em relação a essas variáveis pode ser diferente de zero. O fluxo de gradientes pode atravessar operações com pesos fixos.

**Por que a cabeça é convexa?** Com representação fixa, a Hessiana da BCE da cabeça afim é uma soma de matrizes positivas semidefinidas. Isso se refere aos parâmetros da cabeça, não aos pesos da CNN. A expectativa sobre transformações independentes da cabeça preserva convexidade.

**Fine-tuning garante risco menor?** A ampliação do conjunto de parâmetros pode permitir menor perda de treino em um ideal de otimização global, mas o algoritmo é finito e não convexo. Risco de teste, generalização e sobreajuste são questões distintas.

**Por que não usar diretamente um teorema de adaptação de domínio?** O limite de Ben-David discutido no complemento supõe espaços comuns de entrada e rótulos e uma classe de hipóteses definida. ImageNet multiclasse e nossa tarefa binária exigem alinhamento adicional. Não estimamos os termos do limite.

**O teste demonstra que C supera B?** Observamos 121 e 118 acertos em 128 imagens. Não executamos repetições nem análise inferencial que permita uma conclusão geral. As predições arquivadas permitem uma análise pareada posterior.

**Por que A era constante?** O piloto teve representação quase constante em inferência e BN com estatísticas insuficientemente adaptadas. A revisão amplia o treino e usa momentum 0,9; o checkpoint continua sendo escolhido pela validação. Veja o diagnóstico no notebook.

**O que a comparação de tempo mede?** Tempo local de model.fit, com validação e gravação de checkpoints. C inclui B. O pré-treinamento ImageNet e o download ficam fora desses valores.

**training=False impede fine-tuning?** Não. Mantém BN em inferência. Convoluções com variáveis treináveis ainda recebem gradientes. Neste protocolo também congelamos explicitamente gamma e beta de todas as BN.

## Pronúncia e leitura das fórmulas

Theta identifica a base. Phi identifica a cabeça. R com chapéu é risco empírico, e R sem chapéu é risco populacional. Leia a restrição de B como “minimizar em phi, mantendo theta na origem”. Em C, leia “minimizar em theta dois e phi”. Não é necessário soletrar cada índice das somas.



**Os exemplos provam benefício em qualquer domínio?** Eles demonstram usos estudados com tarefas e avaliações próprias. A utilidade de uma representação precisa ser verificada no destino. Não importamos resultados desses artigos para o piloto de gatos e cães.


**O exemplo financeiro ajusta a rede ao novo mercado?** Na transferência internacional destacada por Jiang et al., a CNN estimada com ações dos EUA é aplicada diretamente aos outros mercados, sem retreinar os pesos. Isso difere de treinar uma nova cabeça ou liberar camadas.

**Redes móveis seguem o mesmo protocolo da MobileNetV2?** Não. O CCTP usa um modelo espaço-temporal, alinhamento de domínios e transferência entre grupos. Compartilha a ideia de usar conhecimento da origem, mas tem dados e método próprios.

## Orientação para ensaio e controle de tempo

Use falas breves nos casos introdutórios, identificando problema, origem, destino e mecanismo. Preserve o tempo de leitura das equações. As pausas e os tempos são estimativas, não duração garantida por contagem de palavras.

Caso os 45 minutos incluam perguntas, planeje aproximadamente 40 minutos de exposição: apresente cada aplicação em cerca de 40 segundos e resuma a derivação da Hessiana e o limite de adaptação em um minuto cada. Todos os slides podem permanecer na apresentação.


**Transferência resolve ausência de rótulos?** O piloto usa supervisão no destino. Sem rótulos, seu objetivo supervisionado não se aplica. Auto-supervisão aprende representações, adaptação não supervisionada de domínio exige hipóteses e rótulos na origem, e zero-shot exige um modelo previamente compatível com as classes.
