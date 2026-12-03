# Notas técnicas do apresentador

37 slides, total planejado de **45 minutos**. Roteiro oral de ensaio em roteiro.md.

## 1. Transfer Learning em redes neurais (00:00–00:45)

FALA SUGERIDA:
Como ensinar uma rede a resolver um novo problema quando os dados disponíveis são limitados? Podemos começar do zero ou aproveitar conhecimento aprendido anteriormente.

Vamos conhecer aplicações em saúde, agricultura, satélites, mercado financeiro e redes móveis. Depois veremos os mecanismos e sua formulação matemática. A parte final examina um piloto real de classificação de gatos e cães com MobileNetV2, destacando desempenho, custo e limites da comparação.

ORIENTAÇÃO:
Apresente a pergunta de pesquisa. Aponte gato e cão como classes ilustrativas.

NOTAS E FONTES:
Objetivo: explicar como reutilizar uma CNN e como avaliar o benefício dessa reutilização. O caso de estudo é a classificação binária de gatos e cães com MobileNetV2. Vamos acompanhar três condições: treinamento do zero, extração de características e ajuste fino. A pergunta experimental é quanto conseguimos adaptar com poucos dados e qual é o custo local dessa adaptação.

O escopo permanece em CNNs para imagens. Não entraremos em métodos específicos de modelos de linguagem. A demonstração combina uma revisão da literatura com um piloto realmente executado. Os números do piloto descrevem esse orçamento reduzido e serão apresentados com suas limitações. Ao final, a diferença entre congelar e descongelar camadas deve ficar clara, assim como a necessidade de considerar o treinamento acumulado.

## 2. Onde a transferência de aprendizado é útil? (00:45–01:30)

FALA SUGERIDA:
Antes de definir o método, vamos olhar para cinco aplicações: exames médicos, doenças em folhas, imagens de satélite, mercado financeiro e redes móveis. Nos dois últimos, veremos a transferência de padrões entre mercados e entre cidades com históricos de tráfego diferentes.

Em todos os casos, perguntamos se conhecimento já aprendido pode ajudar uma tarefa de destino com dados ou rótulos limitados. Isso motiva testar a transferência; os estudos e suas avaliações determinam se ela funciona. As imagens são conceituais. Os próximos slides detalham cada exemplo.

ORIENTAÇÃO:
Apontar os cinco exemplos da esquerda para a direita, incluindo mercado financeiro e telecomunicações. Manter o nível de aplicações, sem fórmulas.

NOTAS E FONTES:
Exemplos de pesquisa: Kermany et al. (2018), DOI10.1016/j.cell.2018.02.010; Mohanty et al. (2016), DOI10.3389/fpls.2016.01419; Jean et al. (2016), DOI10.1126/science.aaf7894. A síntese sobre custos de supervisão é motivação didática, não uma estimativa de economia desses artigos. Ilustração gerada para a aula, sem exames reais, diagnósticos de plantas ou mapas de pesquisa.

Acréscimos visuais: mercado financeiro (monitor e padrão de candles abstrato) e telecomunicações (antena celular e smartphone). Imagens geradas, sem série de preços real, retorno, previsão ou cobertura medida. Fontes dos casos: Jiang, Kelly e Xiu (2023), DOI10.1111/jofi.13268; Wu et al. (2022), DOI10.1109/TNET.2021.3136707. Prompts em presentation/assets/application-additions-prompts.json. O panorama original foi recortado no enquadramento nativo dos objetos do slide para preservar as três ilustrações existentes.

## 3. Imagens médicas: classificação de exames (01:30–02:20)

FALA SUGERIDA:
O primeiro caso envolve imagens de tomografia de coerência óptica da retina, chamadas OCT. A tarefa de destino é classificar esses exames. A origem da representação, porém, pode ser uma grande coleção de imagens naturais.

Kermany e colaboradores, em um artigo da Cell de 2018, utilizaram transferência de uma rede pré-treinada no ImageNet em uma abordagem de análise de imagens médicas. O exemplo mostra uma mudança importante entre a aparência das imagens da origem e a tarefa especializada do destino.

A utilidade está em investigar se as características já aprendidas oferecem um ponto de partida para a nova decisão. A pertinência dessa representação precisa de avaliação no contexto do alvo. O artigo é um exemplo de pesquisa, e seus resultados não equivalem a uma autorização geral de uso clínico.

Guardem essa separação: reutilizamos conhecimento visual, mas a decisão sobre os rótulos do exame precisa ser aprendida e avaliada no destino.

ORIENTAÇÃO:
Percorra origem, representação e classificação de OCT. Explique OCT uma vez e retome a diferença entre base e decisão.

NOTAS E FONTES:
Kermany, Daniel S. et al. (2018). Identifying Medical Diagnoses and Treatable Diseases by Image-Based Deep Learning. Cell172(5):1122-1131.e9, 22/02/2018. DOI10.1016/j.cell.2018.02.010. Página editorial: https://www.sciencedirect.com/science/article/pii/S0092867418301545. Metadados e descrição de transferência ImageNet/OCT recuperados no índice editorial; abertura direta retornou403. Não reproduzimos taxas de desempenho nem extrapolamos validade clínica.

## 4. Agricultura: reconhecimento de doenças em folhas (02:20–03:10)

FALA SUGERIDA:
O segundo exemplo é reconhecer categorias de cultura e doença a partir de fotografias de folhas. Mohanty, Hughes e Salathé, em 2016, estudaram esse problema com o conjunto PlantVillage e compararam redes treinadas do zero com transferência de modelos do ImageNet.

Aqui, a hipótese é que padrões visuais aprendidos anteriormente possam apoiar a distinção de classes agrícolas. A nova decisão precisa relacionar as características da folha aos rótulos do conjunto de destino.

Esse trabalho também prepara uma limitação que veremos depois. O desempenho em imagens coletadas sob condições controladas não se manteve no mesmo nível em imagens externas. Iluminação, fundo e condições de aquisição podem mudar a utilidade das características.

Portanto, o caso motiva a transferência e a avaliação no ambiente de uso. Para introduzir o tema, interessa perceber tanto a reutilização de uma CNN quanto a necessidade de verificar se o alvo avaliado representa a aplicação pretendida.

ORIENTAÇÃO:
Aponte a mudança de categorias do ImageNet para classes de folhas. Use o contraste entre coleta controlada e imagens externas como preparação para domain shift.

NOTAS E FONTES:
Mohanty, Sharada P.; Hughes, David P.; Salathé, Marcel (2016). Using Deep Learning for Image-Based Plant Disease Detection. Frontiers in Plant Science7:1419, publicado22/09/2016. DOI10.3389/fpls.2016.01419. Fonte primária: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2016.01419/full. O trabalho compara AlexNet/GoogLeNet com transferência ImageNet e inicialização do zero e relata queda na avaliação de imagens externas. Não incluímos métricas do artigo no gráfico do piloto.

## 5. Satélites: estimativa de indicadores locais (03:10–04:10)

FALA SUGERIDA:
O terceiro exemplo mostra que transferir uma representação pode apoiar uma tarefa que nem sequer termina em classificação. Jean e colaboradores, na Science de 2016, usaram imagens de satélite e dados de pesquisas locais para estimar indicadores econômicos, como consumo e bens.

O procedimento parte de uma rede pré-treinada no ImageNet. Uma etapa intermediária aprende a prever a intensidade de luzes noturnas a partir de imagens diurnas. As características resultantes são usadas junto à supervisão disponível nas pesquisas para estimar os indicadores de destino.

A ideia didática é usar uma tarefa com sinal de supervisão disponível para aprender características úteis antes de abordar um alvo com dados mais escassos. As luzes noturnas são uma tarefa intermediária, e não o próprio indicador econômico que queremos estimar.

Esse caso amplia o significado de transferência: reaproveitar uma representação pode conectar tarefas diferentes, incluindo uma etapa final de regressão. Os exemplos não usam todos o mesmo protocolo. O que compartilham é a pergunta sobre como conhecimento anterior pode ajudar o aprendizado no destino.

Os próximos exemplos mostram outras formas de reutilização, em finanças e redes móveis.

ORIENTAÇÃO:
Percorra ImageNet, tarefa intermediária e indicador de destino. Distinga o sinal de luz noturna do indicador que o estudo estima.

NOTAS E FONTES:
Jean, Neal; Burke, Marshall; Xie, Michael; Davis, W. Matthew Alampay; Lobell, David B.; Ermon, Stefano (2016). Combining satellite imagery and machine learning to predict poverty. Science353(6301):790-794,19/08/2016. DOI10.1126/science.aaf7894. PDF primário no site de coautor: https://wmadavis.com/papers/JeanEtAl2016.pdf. Fluxo resumido pedagogicamente: ImageNet, predição de luminosidade noturna a partir de imagens diurnas, características para indicadores com supervisão de pesquisas. Não é classificação individual de pessoas e não apresentamos taxas como promessa de generalização.

## 6. Mercado financeiro: transferência entre mercados (04:10–05:10)

FALA SUGERIDA:
Um exemplo financeiro usa a própria representação visual de dados de mercado. Jiang, Kelly e Xiu, no Journal of Finance de 2023, representam históricos de preço e volume de ações como imagens e treinam uma CNN para prever a direção de retornos futuros.

Na análise de transferência internacional, aplicam o modelo estimado com ações dos Estados Unidos a gráficos de outros mercados, sem retreinar seus pesos. O objetivo é investigar a utilidade do conhecimento aprendido onde há mais dados para mercados com amostras locais menores.

Esse caso mostra que transferência não exige sempre ajuste fino. O modelo inteiro pode ser aplicado diretamente ao destino. A comparação com treinamento local permite examinar quando essa reutilização ajuda.

O exemplo é uma investigação empírica com avaliação histórica. A utilidade varia conforme mercado e protocolo. Para o seminário, interessa identificar origem, destino e o fato de que os pesos permanecem fixos nessa etapa.

ORIENTAÇÃO:
Percorra ações dos EUA, CNN preservada e outros mercados. Destaque a transferência direta, distinguindo-a do fine-tuning apresentado depois.

NOTAS E FONTES:
Jiang, Jingwen; Kelly, Bryan; Xiu, Dacheng (2023). (Re-)Imag(in)ing Price Trends. The Journal of Finance78(6):3193-3249. DOI10.1111/jofi.13268. Seção V.A, pp.3233-3235: transferência internacional com CNN estimada nos EUA, sem retreinamento no destino. A entrada contém imagens de histórico de preço e volume; o alvo é direção de retorno futuro. Fonte primária: https://onlinelibrary.wiley.com/doi/abs/10.1111/jofi.13268. PDF de periódico no site de Yale conferido. Edição dezembro2023, primeira publicação online02/08/2023. Não usamos ImageNet neste exemplo, não presumimos ajuste fino e não reproduzimos retornos ou Sharpe como promessa de desempenho futuro.

## 7. Redes móveis: previsão de tráfego celular (05:10–06:10)

FALA SUGERIDA:
Em redes móveis, considere uma cidade com histórico abundante de tráfego celular e outra com poucas observações. Queremos prever a demanda futura na segunda sem depender apenas de seu histórico limitado.

Wu e colaboradores, em um artigo de 2022 da IEEE/ACM Transactions on Networking, propõem o CCTP, uma abordagem de transferência entre cidades para esse problema. O modelo aprende padrões espaciais e temporais na origem e adapta esse conhecimento ao destino.

A adaptação importa porque cidades podem ter distribuições diferentes de tráfego. O estudo inclui alinhamento entre domínios e transferência entre grupos da cidade. O diagrama resume esse processo e não representa a arquitetura completa.

Previsões de demanda podem apoiar planejamento de rede e provisionamento antecipado de serviços. O exemplo se refere a tráfego de comunicação celular. Aqui, os dados já são espaciais e temporais, mostrando que a ideia de reutilizar conhecimento também se estende além da classificação de fotografias.

ORIENTAÇÃO:
Aponte origem rica em dados e destino com poucos dados. Explique que o tráfego é o da rede celular e relacione a previsão ao planejamento de recursos.

NOTAS E FONTES:
Wu, Qiong; He, Kaiwen; Chen, Xu; Yu, Shuai; Zhang, Junshan (2022). Deep Transfer Learning Across Cities for Mobile Traffic Prediction. IEEE/ACM Transactions on Networking30(3):1255-1267. DOI10.1109/TNET.2021.3136707. Edição01/06/2022. Registro institucional primário com autores, resumo e metadados: https://experts.azregents.edu/en/publications/deep-transfer-learning-across-cities-for-mobile-traffic-predictio/. DOI editorial não acessível pela ferramenta na consulta. O CCTP pré-treina um modelo espaço-temporal na cidade de origem, inclui adaptador adversarial entre domínios e transferência entre clusters. O slide é uma síntese conceitual, sem detalhar GAN nem atribuir a este caso a política de congelamento da MobileNetV2. Não confundir tráfego de rede móvel com fluxo viário.

## 8. Custo de aprender representações (06:10–06:55)

FALA SUGERIDA:
Uma CNN treinada do zero precisa aprender uma representação e uma regra de decisão usando os dados disponíveis. Em um alvo pequeno, muitos parâmetros precisam ser estimados com poucos exemplos. Isso motiva reutilizar pesos obtidos em uma tarefa com supervisão abundante.

O diagrama distingue esses custos. No caminho superior, base e cabeça começam aleatórias. No inferior, a representação já passou por treinamento na origem e recebe adaptação no destino. O custo desse pré-treinamento existiu. Nossos tempos medem apenas a adaptação local.

As revisões de Iman e colaboradores, de 2023, e Zhao e colaboradores, de 2024, situam esse uso de conhecimento anterior em um conjunto mais amplo de métodos. Aqui, o mecanismo estudado é a transferência de parâmetros de uma CNN supervisionada.

Menos parâmetros treináveis podem reduzir o trabalho de otimização, mas a base congelada ainda calcula características. Como usamos augmentation online, repetimos esse cálculo durante o treinamento. Portanto, quantidade de parâmetros e tempo não são grandezas equivalentes.

ORIENTAÇÃO:
Percorra os dois caminhos. Faça uma pausa antes de distinguir custo local e pré-treinamento.

NOTAS E FONTES:
Treinar do zero envolve aprender representações úteis e a decisão final a partir do mesmo conjunto de treinamento. Em imagens, os pixels têm estrutura espacial complexa. Mesmo uma tarefa com apenas duas classes exige mais do que contar cores ou procurar uma regra fixa. Quando os rótulos são poucos, o ajuste pode se tornar instável e a rede pode memorizar particularidades da amostra.

A transferência começa com uma base que já passou por otimização em outro conjunto. O custo de origem existiu e não desaparece. Ele é compartilhado entre diferentes usos do modelo, enquanto o experimento mede apenas o custo de adaptação no destino. Esta distinção evita afirmar que a transferência é gratuita.

A quantidade de pesos atualizados também influencia memória e backpropagation, mas uma base congelada continua calculando suas saídas. No nosso caso, a augmentation online impede simplesmente reutilizar um único vetor fixo para cada imagem. Pausa sugerida: perguntar à turma quais informações de uma imagem poderiam ser úteis para mais de uma classe.

Fontes: Iman et al. (2023), https://doi.org/10.3390/technologies11020040. Zhao et al. (2024), https://doi.org/10.1016/j.eswa.2023.122807.

## 9. Motivações para Transfer Learning (06:55–07:45)

FALA SUGERIDA:
A implementação parte de três restrições. Primeiro, obter rótulos pode exigir especialistas, tempo e dinheiro. Isso limita quantos exemplos do destino estão disponíveis para aprender uma representação inteira. Segundo, o orçamento local de treinamento pode ser pequeno. Uma base previamente aprendida oferece um ponto de partida, embora seu custo externo continue existindo. Terceiro, precisamos de padrões úteis ao novo problema.

Esses fatores motivam testar transferência, mas não garantem benefício. Uma origem pouco relacionada pode trazer padrões inadequados. No nosso piloto, poucos exemplos rotulados e orçamento curto motivam começar pela cabeça congelada e avaliar depois o ajuste fino.

ORIENTAÇÃO:
Apontar cada restrição e relacionar a um caso inicial: especialista em exames, histórico escasso em uma nova cidade e padrões compartilhados entre tarefas. Não apresentar economia de rótulos como resultado medido no piloto.

NOTAS E FONTES:
Fundamentação conceitual: Pan e Yang (2010), DOI 10.1109/TKDE.2009.191; Iman et al. (2023), DOI 10.3390/technologies11020040. São razões para avaliar transferência, não garantias nem resultados desta execução. O experimento mede um orçamento fixo de rótulos; não estima uma curva de eficiência amostral. O pré-treinamento externo não entra no tempo local.

## 10. Quando a transferência faz sentido? (07:45–08:45)

FALA SUGERIDA:
A referência visual resume três condições favoráveis. Primeiro, origem e destino precisam de entradas ou representações compatíveis. Não precisam conter as mesmas observações; aqui, ambos trabalham com imagens RGB. Segundo, é comum que a origem tenha muito mais dados do que o destino. Isso torna atraente reutilizar o aprendizado anterior, mas a desigualdade no tamanho dos conjuntos não é uma condição universal nem garante benefício.

Terceiro, as características aprendidas devem ser úteis à tarefa de destino. Contornos e texturas podem ajudar a reconhecer gatos e cães; características muito especializadas podem transferir pior. No projeto, isso motiva testar a base fixa antes de liberar parte dela.

Esses critérios orientam uma hipótese. Validação, comparação com treino do zero e teste reservado é que sustentam a avaliação no destino.

ORIENTAÇÃO:
Relacionar a imagem RGB da origem ao destino e separar compatibilidade de entrada de igualdade de exemplos. Usar S e T para não confundir origem/destino com os braços A/B/C do piloto.

NOTAS E FONTES:
Síntese didática inspirada na referência visual de aula fornecida pelo usuário, identificada como Andrew Ng. Fundamentação acadêmica: Pan e Yang (2010), DOI 10.1109/TKDE.2009.191; Yosinski et al. (2014), How transferable are features in deep neural networks? Os critérios não são condições necessárias e suficientes. Transferência também pode envolver espaços heterogêneos se houver alinhamento adequado; a apresentação enfatiza o caso de imagens compatíveis. O piloto não mede uma curva de rótulos nem a divergência dos domínios.

## 11. Rótulos escassos e ausência de rótulos (08:45–09:45)

FALA SUGERIDA:
Convém separar o regime de supervisão do reaproveitamento de conhecimento. Com poucos rótulos no destino, podemos treinar a cabeça de uma representação pronta ou ajustar parte dela. Se há uma pequena parte rotulada e muitos exemplos sem rótulo, métodos semissupervisionados combinam esses grupos e podem ser associados à transferência. FixMatch é um exemplo de consistência e pseudorrótulos.

Sem rótulos no destino, a BCE supervisionada do nosso piloto não pode ser calculada. Auto-supervisão, como SimCLR, aprende representações com objetivos definidos a partir dos próprios dados; isso não fornece automaticamente a decisão gato ou cão. Adaptação de domínio pode usar rótulos da origem e destino não rotulado, sob hipóteses próprias. Zero-shot é outra possibilidade quando o modelo pré-treinado e a descrição das classes são compatíveis, como em CLIP.

Portanto, transferência e tipo de supervisão podem ser combinados. O piloto continua supervisionado no destino.

ORIENTAÇÃO:
Destacar a diferença entre poucos rótulos e nenhum. A tabela apresenta regimes de dados; não são braços adicionais implementados. Reservar detalhes de SimCLR, FixMatch e CLIP para as notas e perguntas.

NOTAS E FONTES:
Pan e Yang (2010): taxonomia de transferência. Chen, Kornblith, Norouzi e Hinton (2020), SimCLR, ICML/PMLR119:1597–1607, https://proceedings.mlr.press/v119/chen20j.html. Sohn et al. (2020), FixMatch, NeurIPS33, https://proceedings.neurips.cc/paper/2020/hash/06964dce9addb1c5cb5d6e3d9838f733-Abstract.html. Radford et al. (2021), CLIP, ICML/PMLR139:8748–8763, https://proceedings.mlr.press/v139/radford21a.html. A auto-supervisão aprende representações sem rótulos manuais na etapa de pré-treinamento; linear probing supervisionado ainda usa rótulos. Pseudorrótulos não eliminam a necessidade de avaliação independente. Zero-shot usa supervisão prévia externa e pode sofrer mudança de domínio. Nenhum desses métodos adicionais foi executado no piloto.

## 12. Treinamento do zero e transferência (09:45–10:45)

FALA SUGERIDA:
Agora podemos comparar as decisões de treinamento em alto nível. Do zero, base e cabeça começam aleatórias e aprendem no destino. Isso evita depender de uma representação externa, mas aprender tudo com poucos exemplos e poucas atualizações pode ser difícil.

Na extração de características, a base pronta permanece fixa e só a cabeça aprende. Há menos variáveis de otimização e menor capacidade de adaptar a representação. No ajuste fino, continuamos a partir da solução anterior e liberamos também parte da base. Isso aumenta a flexibilidade e exige cuidado com sobreajuste e taxa de aprendizado.

Não há um vencedor universal. A escolha depende de dados rotulados, relação entre domínios e orçamento. O procedimento didático será testar B como referência, liberar parte da base em C e comparar com A sob o protocolo declarado. A formulação matemática a seguir tornará explícitas essas restrições.

ORIENTAÇÃO:
Ler as linhas como escolhas sobre inicialização e parâmetros atualizados. Destacar flexibilidade versus necessidade de dados e validação; não confundir quantidade de parâmetros treináveis com custo de inferência.

NOTAS E FONTES:
Pan e Yang (2010); Yosinski et al. (2014), https://proceedings.neurips.cc/paper/2014/hash/375c71349b295fbe2dcdca9206f20a06-Abstract.html ; guia Keras, https://keras.io/guides/transfer_learning/. A tabela descreve a configuração do projeto: C continua B. Os três braços têm mesma arquitetura de inferência; A treina BN e B/C preservam BN. Orçamento, supervisão externa e política de BN diferem e limitam a atribuição causal. Semissupervisão e auto-supervisão são regimes/objetivos que podem compor o pré-treinamento ou a adaptação; não equivalem por definição à transferência.

## 13. Pergunta de pesquisa e percurso (10:45–11:30)

FALA SUGERIDA:
Os exemplos levantam duas perguntas: o que uma rede reutiliza e quais evidências mostram que isso ajuda no destino?

O percurso acompanha essas perguntas. Primeiro distinguiremos representação e decisão. Depois formalizaremos domínio e tarefa e examinaremos quais parâmetros podem aprender em cada estratégia. Por fim, conectaremos essas escolhas ao código e aos resultados do piloto.

Guardem a distinção entre reutilizar diretamente e adaptar: os exemplos que acabamos de ver usam mecanismos diferentes.

ORIENTAÇÃO:
Apresente as perguntas orientadoras. Aponte os blocos do percurso sem introduzir símbolos.

NOTAS E FONTES:
Perguntas e percurso elaborados para este seminário. A hipótese depende da relação entre origem e alvo e não antecipa os resultados.

## 14. Intuição: reutilizar uma representação (11:30–13:00)

FALA SUGERIDA:
O primeiro desenho mostra o fluxo geral. Na origem, um modelo aprende com muitos exemplos do ImageNet. Para o destino, usamos a mesma arquitetura de base, inicializada com os pesos já aprendidos, e acrescentamos uma cabeça para gato ou cão. Não estamos copiando as imagens de origem para o pequeno conjunto do destino.

O que passa entre os modelos são parâmetros que codificam uma representação. A adaptação usa os rótulos do destino: podemos manter a base fixa e aprender só a cabeça, ou ajustar também parte da base. A seta descreve a transferência de parâmetros adotada neste projeto; a literatura inclui outras formas de transferência.

O conhecimento anterior oferece um ponto de partida, mas sua utilidade precisa ser avaliada na nova tarefa. O próximo desenho abre essa base em blocos para mostrar a intervenção na rede.

ORIENTAÇÃO:
Percorrer os dados da origem, o modelo e a seta de pesos para o destino. Distinguir transferência de parâmetros de transferência dos exemplos. Abrir a rede no slide seguinte.

NOTAS E FONTES:
Diagrama conceitual autoral. Representação distribuída não equivale a um conjunto literal de detectores semânticos. Fontes de contexto: Pan e Yang (2010), DOI 10.1109/TKDE.2009.191; Iman et al. (2023), DOI 10.3390/technologies11020040.

Diagrama autoral de fluxo origem/destino inspirado na terceira referência visual fornecida pelo usuário. Usamos S/T para evitar confusão com os braços experimentais A/B/C. A inicialização com pesos é a forma de transferência do projeto, não uma definição exclusiva de toda a área. Não afirmamos que muitos dados na origem sejam condição necessária e suficiente.

## 15. O que mudamos na rede neural? (13:00–14:20)

FALA SUGERIDA:
O desenho é esquemático. Cada coluna resume uma etapa da representação, e não uma camada literal da MobileNetV2. A rede de origem tinha uma cabeça para mil classes. Na implementação carregamos a base com include_top=False: conceitualmente deixamos essa cabeça de fora e conectamos uma cabeça nova para gato ou cão.

Em B, a representação pré-treinada permanece fixa. Apenas os pesos e o viés da nova cabeça aprendem com os exemplos rotulados do destino. Mesmo congelada, a base continua calculando características a cada imagem.

Em C, começamos no melhor checkpoint de B e liberamos as convoluções dos blocos superiores a partir de block_13_expand, além da cabeça. A taxa de aprendizado é menor e o otimizador é novo. Todas as Batch Normalization continuam fixas, inclusive nos blocos superiores.

Agora o que chamamos de transferência fica visível: preservamos conhecimento na base, substituímos a decisão original e escolhemos quanto da representação poderá ser adaptado.

ORIENTAÇÃO:
Percorrer a linha da origem e apontar a cabeça omitida. Depois comparar as linhas B/C: cinza é fixo no destino, azul é ajustável. Explicar que o número de círculos não corresponde a neurônios ou camadas reais.

NOTAS E FONTES:
Diagrama autoral inspirado na referência visual fornecida pelo usuário (aula identificada como Andrew Ng), adaptado ao protocolo MobileNetV2 do seminário. Colunas e círculos são abstrações de blocos, sem correspondência literal a uma CNN densa. Origem: ImageNet, 1000 classes; o código usa include_top=False e não chega a carregar/apagar a cabeça original. B usa base fixa e Dense(1,sigmoid); C continua B, libera convoluções superiores e preserva todas as BN. Fontes: Sandler et al. (2018); guia Keras https://keras.io/guides/transfer_learning/ ; src/models.py. A figura não apresenta resultados ou pesos medidos.

## 16. Domínio, tarefa e transferência (14:20–15:50)

FALA SUGERIDA:
Agora vamos dar nomes precisos às distinções que acabamos de visualizar. Na formulação de Pan e Yang, distinguimos domínio e tarefa. O domínio D reúne o espaço de entradas X e a distribuição marginal P de X. A tarefa T reúne os rótulos Y e a relação preditiva que desejamos aprender, representada aqui por P de Y dado X.

Os índices S e T indicam origem e destino. Há transferência quando usamos conhecimento da origem para melhorar o aprendizado no destino, com diferenças de domínio, tarefa ou ambos. A amostra finita de treinamento é outra entidade: são n pares de entrada e rótulo observados do destino.

No nosso caso, a origem é a classificação multiclasse do ImageNet. O destino é a classificação binária de gatos e cães. A troca do espaço de rótulos já caracteriza uma mudança de tarefa. Não precisamos presumir que o único fenômeno é uma mudança na marginal das imagens.

A figura mostra categorias naturais apenas como apoio conceitual. Ela não contém amostras do ImageNet. A informação transferida está nos parâmetros da base. A nova cabeça aprende a decisão binária usando os rótulos disponíveis no destino.

Essa separação é importante porque resultados teóricos para adaptação com o mesmo espaço de rótulos não se aplicam automaticamente à troca de uma cabeça multiclasse por uma binária.

ORIENTAÇÃO:
Leia cada símbolo uma única vez. Aponte as categorias e depois a tarefa binária.

NOTAS E FONTES:
Uma descrição útil distingue domínio e tarefa. O domínio envolve o espaço de entradas e sua distribuição. A tarefa envolve o espaço de rótulos e a função que desejamos aprender. Na formulação histórica de Pan e Yang, transferimos conhecimento quando a origem e o destino diferem em domínio, tarefa ou ambos. O importante não é apenas copiar um arquivo de pesos, mas utilizar informação aprendida anteriormente para apoiar o aprendizado no destino.

Aqui, a origem é a classificação de imagens naturais no ImageNet e o destino é distinguir gato de cão. O alvo tem menos classes e poucas imagens rotuladas. Podemos escrever a rede como uma composição de uma representação h e uma cabeça g. A base transforma a imagem em características e a cabeça produz a probabilidade da classe cão.

Na extração de características, alteramos os parâmetros da cabeça e mantemos a representação. No ajuste fino, permitimos alterar também parte da representação. Essa notação serve para localizar onde o aprendizado acontece, com a derivação apresentada no complemento matemático.

O caso é favorável porque origem e alvo contêm imagens naturais e categorias relacionadas. Portanto, ele ilustra adaptação de uma representação pertinente, mas não demonstra que o mesmo protocolo funcionaria em radiografias ou imagens de satélite.

Fonte: Pan e Yang (2010), https://doi.org/10.1109/TKDE.2009.191.

Formulação: D=(X,P_X), T=(Y,P(Y|X)); origem S e destino T. D é uma distribuição/espaço, enquanto S_T={(x_i,y_i)} é amostra finita. A mudança de cabeça multiclasse para binária muda a tarefa. A notação probabilística explicita o alvo preditivo da definição de Pan e Yang.

## 17. Representação e classificador (15:50–17:05)

FALA SUGERIDA:
Escrevemos a representação como z igual a h de x com parâmetros theta. Após a média global, a MobileNetV2 de largura um produz um vetor com mil duzentas e oitenta componentes. A cabeça usa pesos w e viés b, agrupados em phi.

A probabilidade de cão é a sigmoid de w transposto z mais b. Isso corresponde a regressão logística sobre as características produzidas pela base. A decisão usa o limiar zero vírgula cinco. A cabeça tem mil duzentos e oitenta pesos e um viés.

A ilustração de bordas, texturas e partes ajuda a imaginar uma representação distribuída. Ela não mostra ativações medidas. Yosinski e colaboradores estudaram empiricamente como a transferibilidade varia entre camadas. Sandler e colaboradores fundamentam a arquitetura MobileNetV2 usada aqui.

Na inferência, essa composição é determinística. Durante o treinamento, augmentation e dropout introduzem aleatoriedade, que vamos tratar explicitamente nas notas matemáticas.

ORIENTAÇÃO:
Associe theta à base e phi à cabeça. Explique dimensão e limiar junto às equações.

NOTAS E FONTES:
Acompanhe o exemplo da esquerda para a direita. Primeiro temos uma imagem completa. Os círculos destacam bordas, textura da pelagem e partes como olho e orelha. A ideia é mostrar que uma representação visual pode combinar padrões de diferentes graus de complexidade. A última imagem retoma o objeto completo, sem afirmar que a rede contém um detector único e explícito de gato.

Esta é uma ilustração conceitual gerada para a aula. Não é uma visualização de filtros, mapas de ativação, atenção ou evidência do nosso modelo. As representações de CNNs são distribuídas, e nem toda camada corresponde de forma rígida a uma categoria interpretável de padrão. A explicação ajuda a localizar o que pode ser reutilizado, com essa ressalva.

A MobileNetV2 implementa essa transformação com blocos invertidos: expansão por convolução 1×1, convolução depthwise e projeção linear 1×1. A conexão residual aparece quando dimensões e stride permitem. No experimento removemos o classificador original. A base produz características que, após média global, formam um vetor de 1.280 componentes na largura 1,0. Dropout e uma Dense sigmoid formam a cabeça binária, com 1.281 parâmetros. A entrada de 160×160 em RGB recebe a escala de zero a 255 para menos um a um dentro do modelo.

Fontes: Sandler et al. (2018), https://doi.org/10.1109/CVPR.2018.00474. Keras Applications, https://keras.io/api/applications/mobilenet/. Ilustração autoral produzida com a ferramenta de geração de imagens, sem dados experimentais.

Definição: z=h(x;theta) em R^1280, phi=(w,b), p=sigmoid(w^T z+b). A cabeça tem 1281 parâmetros. Yosinski et al. (2014), https://proceedings.neurips.cc/paper_files/paper/2014/hash/532a2f85b6977104bc93f8580abbb330-Abstract.html. Interpretação visual distribuída e esquemática.

## 18. MobileNetV2 no estudo de caso (17:05–18:30)

FALA SUGERIDA:
Já localizamos a base e a cabeça. Agora podemos especializar essa decomposição na arquitetura usada. MobileNetV2 organiza parte importante da computação em blocos com expansão por convolução um por um, uma convolução depthwise e uma projeção linear um por um.

A expansão aumenta o número de canais no interior do bloco. A operação depthwise aplica filtros espaciais separadamente por canal. A projeção combina canais e retorna a um espaço mais estreito. A conexão residual existe quando as dimensões e o stride permitem. O diagrama simplifica esses componentes e omite detalhes de normalização e ativação para mostrar o fluxo principal.

Essa estrutura fundamenta o nome residual invertido e gargalo linear no artigo de Sandler e colaboradores. Não precisamos derivar todos os blocos para compreender a transferência. Precisamos identificar onde termina a representação reutilizada e onde começa a decisão do destino.

No projeto, removemos o classificador original do ImageNet. Após a base, uma média global produz mil duzentas e oitenta características. Aplicamos dropout no treinamento e uma camada densa com sigmoid. A entrada RGB tem cento e sessenta pixels por lado e o modelo a reescala para o intervalo de menos um a um.

Assim, a notação anterior corresponde diretamente a partes do código. Theta reúne a base convolucional. Phi reúne os pesos e o viés da cabeça binária.

ORIENTAÇÃO:
Percorra o bloco da esquerda para a direita. Depois aponte a separação base/cabeça. Não enumere cada camada da rede.

NOTAS E FONTES:
Sandler et al. (2018), MobileNetV2: Inverted Residuals and Linear Bottlenecks, DOI 10.1109/CVPR.2018.00474. Implementação src/models.py. O diagrama omite BN e ReLU6 e mostra residual apenas sob compatibilidade de dimensões e stride.

## 19. Da probabilidade ao objetivo de treino (18:30–20:00)

FALA SUGERIDA:
O classificador produz uma probabilidade, mas ainda precisamos definir o que significa aprender. Para uma imagem rotulada como cão, desejamos alta probabilidade de cão. Para uma imagem de gato, desejamos baixa probabilidade de cão.

A entropia cruzada binária expressa essa preferência. Se o rótulo é um, a perda se reduz ao negativo do logaritmo de p. Se o rótulo é zero, a perda usa o negativo do logaritmo de um menos p. Uma previsão confiante e errada recebe uma penalização elevada.

Vejam o exemplo de um cão. Atribuir probabilidade zero vírgula nove produz uma perda próxima de zero vírgula onze. Atribuir zero vírgula um produz uma perda próxima de dois vírgula trinta. São exemplos calculados da função de perda, sem relação com predições específicas do piloto.

O risco empírico é a média dessas perdas nos exemplos de treinamento. R com chapéu indica que usamos uma amostra finita. Em cada estratégia, mudaremos quais parâmetros podem diminuir esse mesmo tipo de objetivo.

Na execução, augmentation e dropout tornam o treinamento estocástico. A versão completa do objetivo inclui uma expectativa sobre essas transformações. A fórmula projetada mostra a forma básica para facilitar a leitura. Ela não inclui uma penalização adicional de proximidade aos pesos de origem. Depois vamos distinguir essa perda de treinamento da acurácia e do risco de erro no teste.

ORIENTAÇÃO:
Comece pelo exemplo y=1 antes de ler a fórmula geral. Pause entre a perda de uma imagem e a média da amostra.

NOTAS E FONTES:
Definição da entropia cruzada binária, logaritmo natural. Valores ilustrativos calculados: -log(0.9)=0.1053605, -log(0.1)=2.3025851. Não são dados experimentais. Ver docs/mathematical_foundations.md, seção 2.

## 20. Feature Extraction como otimização restrita (20:00–21:30)

FALA SUGERIDA:
Com a perda definida, podemos localizar o aprendizado em B. O diagrama mostra o mesmo processamento da imagem, mas agora a restrição aparece no objetivo matemático.

Em B, os parâmetros theta recebem o valor pré-treinado theta S e ficam fixos. O problema passa a minimizar o risco apenas em phi. A restrição está no conjunto de variáveis que o otimizador pode atualizar. O gradiente em relação a theta pode existir, mas a atualização de theta é zero.

A restrição também muda a geometria do problema. No próximo slide vamos derivar por que a cabeça afim com BCE tem um objetivo convexo quando a representação está fixa.

Essa propriedade não assegura convergência de um treinamento curto nem boa generalização. No código usamos Adam, augmentation e dropout. A expressão do slide mostra a forma básica do objetivo. A expectativa sobre essas transformações aparece no complemento.

O diagrama conserva o forward pass pela base azul. Apenas os mil duzentos e oitenta e um parâmetros da cabeça laranja recebem atualizações.

ORIENTAÇÃO:
Leia “minimizar em phi”. Aponte a base azul e a cabeça laranja. Reserve uma pausa para a convexidade.

NOTAS E FONTES:
No experimento B, carregamos os pesos do ImageNet e congelamos a base. A imagem passa normalmente pela CNN. O vetor resultante alimenta a cabeça binária, cujos pesos começam aleatórios e são treinados com as imagens do alvo. A cor azul no diagrama indica pesos que permanecem fixos. A cor laranja indica pesos que o otimizador atualiza.

Congelar não significa apagar camadas ou impedir cálculo de características. Significa excluí-las do conjunto de variáveis treináveis. A base continua realizando o forward pass. Como só a cabeça aprende, o processo costuma exigir menos memória de otimização e pode se adaptar rapidamente, mas isso depende da utilidade das características disponíveis.

Há duas maneiras comuns de implementar essa estratégia. Uma é pré-computar características e treinar depois a cabeça. Outra é manter a base dentro do modelo. Usamos a segunda para poder gerar variações das imagens a cada época. Por isso, os tempos não representam uma versão com features armazenadas previamente.

No código, base.trainable recebe False antes de compilar. A chamada da base usa training=False, mantendo Batch Normalization em inferência. É útil distinguir a flag de atualização de pesos do modo de execução da camada. Essa diferença ficará ainda mais importante na etapa C.

Fonte: guia oficial Keras, https://keras.io/guides/transfer_learning/.

BCE: ell(y,p)=-y log p-(1-y) log(1-p). Rhat_T(theta,phi)=1/n sum_i ell(y_i,f(x_i;theta,phi)). B minimiza apenas em phi com theta=theta_S. A atualização de theta é zero, embora sua derivada possa existir. Com features fixas, a cabeça logística tem Hessiana positiva semidefinida. Augmentation e dropout independentes de phi preservam convexidade em expectativa. Adam finito não garante solução global. Consulte docs/mathematical_foundations.md.

## 21. Geometria da cabeça logística (21:30–23:30)

FALA SUGERIDA:
A estratégia B permite uma observação matemática útil. Se a base permanece fixa, cada imagem fornece um vetor de características que não depende dos parâmetros da cabeça. Acrescentamos uma coordenada constante a esse vetor para incorporar o viés.

Chamemos esse vetor aumentado de v e os parâmetros da cabeça de q. O escore passa a ser q transposto v. Ao derivar a entropia cruzada em relação a q, aparece o erro p menos y multiplicando o vetor de características.

A segunda derivada é uma soma de produtos externos v vezes v transposto, ponderados por p vezes um menos p. Cada peso é não negativo. Para verificar que a Hessiana é positiva semidefinida, tomamos qualquer direção r: a forma quadrática vira uma soma de quadrados com coeficientes não negativos.

Isso demonstra convexidade na cabeça afim. Não afirma convexidade da CNN inteira nem assegura um minimizador finito único. Se houver separabilidade sem regularização, o ínfimo pode ser aproximado com pesos crescentes. E três épocas de Adam não constituem uma prova de convergência.

Com dropout e augmentation independentes da cabeça, podemos condicionar às características aleatórias. A perda continua convexa em q para cada realização, e a expectativa preserva essa propriedade. Ao liberar a base no ajuste fino, as características passam a depender de parâmetros que também aprendem. A garantia anterior deixa de caracterizar o problema conjunto.

O propósito da derivação é explicar uma diferença estrutural entre as estratégias. Generalização continuará dependendo dos dados e da avaliação.

ORIENTAÇÃO:
Revele a lógica verbalmente: características fixas, gradiente, Hessiana, soma de quadrados. Reserve 20 segundos para acompanhar a última linha.

NOTAS E FONTES:
Derivação elementar deste material, sem reivindicação de novidade. Fórmulas completas e hipóteses em docs/mathematical_foundations.md, seção 4. Não confundir convexidade, convergência finita e generalização.

## 22. Fine-Tuning e espaço de parâmetros (23:30–25:30)

FALA SUGERIDA:
Para descrever C, separamos theta em dois grupos. Theta um reúne a região que permanece fixa. Theta dois reúne as convoluções superiores que liberamos para adaptação. Agora minimizamos o risco em theta dois e phi, mantendo theta um no valor de origem.

A inicialização é essencial: C começa com a base de B e com a cabeça do melhor checkpoint de B. Como B não alterou a base, theta dois ainda contém os pesos de origem. Já phi contém aprendizado do destino. C é uma continuação e seu custo acumulado inclui B.

No diagrama, compare as colunas. Os blocos superiores passam de azul para laranja. O limite implementado é block_13_expand, com Batch Normalization excluída do descongelamento. Essa escolha é um hiperparâmetro do protocolo, sem pretensão de ser universal.

Depois da mudança, recompilamos o modelo com um novo Adam. A taxa passa de dez elevado a menos três para dez elevado a menos cinco, cem vezes menor. O novo otimizador reinicia seus momentos, mas os pesos continuam do checkpoint.

Matematicamente, uma máscara pode restringir a direção de atualização às coordenadas liberadas. Para Adam, essa direção incorpora momentos e escala adaptativa. Não devemos representar a implementação como se fosse simplesmente descida de gradiente sem esses termos.

O ajuste fino amplia a liberdade de adaptação e pode também ajustar ruído do treinamento. Selecionamos o checkpoint pela validação. A melhoria no teste permanece uma questão empírica.

ORIENTAÇÃO:
Compare as linhas B e C por coluna. Leia a inicialização e explique o novo Adam.

NOTAS E FONTES:
O experimento C começa exatamente no melhor checkpoint de B, escolhido pela loss de validação. Não descartamos a cabeça aprendida e não reinicializamos a base. Descongelamos as camadas superiores a partir do bloco 13, preservando as anteriores. O limite é configurável e não deve ser interpretado como um valor universal.

Em seguida recompilamos o modelo, pois mudar trainable exige atualizar quais variáveis o treinamento considera. Criamos um novo Adam e reduzimos a taxa de aprendizado de 10 elevado a menos três para 10 elevado a menos cinco. O objetivo é permitir mudanças graduais sem perturbar de maneira abrupta as representações já úteis. Isso não garante que o teste melhorará.

Batch Normalization exige cuidado. Ela possui estatísticas móveis, além de parâmetros afins. No nosso protocolo, todas as camadas BN permanecem não treináveis e a base continua sendo chamada com training=False. Portanto, outras convoluções descongeladas aprendem, enquanto BN usa as estatísticas do pré-treinamento. Isso evita que minibatches pequenos alterem essas estimativas. No experimento A, em contraste, BN aprende normalmente, pois não há estatísticas úteis de origem a preservar.

Destaque o vínculo temporal: o tempo para obter C inclui primeiro obter B. Se olharmos apenas os segundos da etapa adicional, subestimamos o custo da solução. O JSON registra o hash do checkpoint pai para tornar essa relação auditável. A comparação correta apresenta tanto tempo adicional quanto acumulado.

Fonte: guia oficial Keras, https://keras.io/guides/transfer_learning/.

C minimiza em theta_2 e phi com theta_1 fixo na origem. Inicialização (theta_2^0,phi^0)=(theta_2,S,phi_Bbest). Máscara de atualização no complemento usa direção Adam, não um gradiente SGD. BN excluída da máscara. Novo Adam e recompilação após liberar a partir de block_13_expand.

## 23. Congelamento e atualização dos pesos (25:30–26:45)

FALA SUGERIDA:
Podemos expressar o congelamento por uma máscara sobre as coordenadas do vetor de parâmetros. Uma coordenada com máscara zero permanece fixa. Uma coordenada com máscara um pode receber a direção de atualização calculada pelo otimizador.

Essa distinção responde a uma confusão frequente: congelar não exige que a derivada matemática da perda naquela variável seja zero. O protocolo restringe sua atualização. Os gradientes ainda podem atravessar operações fixas e alcançar parâmetros treináveis em outra parte da composição.

No experimento usamos Adam. Por isso, u na equação representa uma direção que inclui momentos e escala adaptativa, e não simplesmente o gradiente cru de uma iteração de SGD. A máscara é uma descrição matemática. Na implementação, Keras exclui as variáveis congeladas do conjunto atualizado.

Em B, só a cabeça está liberada. Em C, liberamos também convoluções superiores e recompilamos com um novo Adam. A taxa cai cem vezes. Os pesos continuam do checkpoint, enquanto os estados do novo otimizador começam novamente.

A taxa menor é uma escolha conservadora para adaptar representações úteis. Ela não elimina sobreajuste nem garante melhoria de teste. O número de camadas liberadas e a taxa são escolhas que precisamos avaliar na validação, preservando o teste para a comparação final.

ORIENTAÇÃO:
Associe cada zero e um da máscara aos blocos do diagrama anterior. Diferencie pesos do modelo e estados do otimizador.

NOTAS E FONTES:
Formulação do protocolo implementado em src/models.py e src/train.py. Guia Keras: https://keras.io/guides/transfer_learning/. u é direção Adam e m é uma máscara conceitual. Não atribuir atualização SGD à implementação.

## 24. Batch Normalization na transferência (26:45–28:30)

FALA SUGERIDA:
Em B e C, mantemos a normalização aprendida no ImageNet: médias, variâncias e parâmetros afins permanecem fixos. Isso evita substituir essas estatísticas por estimativas de um destino pequeno. As convoluções liberadas de C continuam recebendo gradientes.

Em A, a BN precisa aprender suas próprias estatísticas. O piloto original, com três épocas e momentum 0,999, terminou com representação praticamente constante na inferência. Na revisão, usamos momentum 0,9 e ampliamos o orçamento de treino. A validação registra a dispersão das saídas e escolhe o checkpoint pela perda.

A avaliação continua em inferência. Usar training=True no teste alteraria o procedimento e não corrigiria a estimativa de generalização.

ORIENTAÇÃO:
Contrastar a BN fixa em B/C com a adaptação das estatísticas em A. Mostrar no notebook o diagnóstico histórico, sem trocar o teste para modo de treino.

NOTAS E FONTES:
BN(a)=gamma(a-mu_S)/sqrt(v_S+epsilon)+beta em inferência; v_S é variância móvel armazenada. B/C preservam parâmetros afins e estatísticas. training=False não bloqueia os gradientes das convoluções desbloqueadas. A usa BN de treinamento. Fonte: Ioffe e Szegedy (2015), https://proceedings.mlr.press/v37/ioffe15.html; guia Keras https://keras.io/guides/transfer_learning/.

Revisão executada: BN de A com momentum 0,9; B/C mantêm momentum da arquitetura original e estado fixo. Monitoramento de min/max/desvio padrão na validação a cada época. As estatísticas do lote do teste não foram usadas para calibrar a rede.

## 25. Síntese das três estratégias (28:30–29:15)

FALA SUGERIDA:
A tabela reúne as estratégias do experimento. A treina base e cabeça a partir de pesos aleatórios. B mantém a base do ImageNet e treina apenas a cabeça. C continua o checkpoint de B e libera também parte da base.

A arquitetura de inferência é comum, mas a história de otimização difere. O custo acumulado de C inclui B. A também usa outra política de Batch Normalization. Portanto, comparamos protocolos completos sob o orçamento descrito. Essas diferenças precisam acompanhar a interpretação dos resultados.

ORIENTAÇÃO:
Leia a tabela por colunas. Pergunte à turma de onde vêm os pesos iniciais de C e retome a resposta no custo acumulado.

NOTAS E FONTES:
Configuração real do projeto. A: 2225153 parâmetros treináveis; B:1281; C:1664641. Total comum:2259265. C continua B. Valores vêm de results/metrics/summary.json.

## 26. Evidências da literatura (29:15–30:45)

FALA SUGERIDA:
Três trabalhos ajudam a transformar a intuição em decisões de protocolo. Yosinski e colaboradores, em 2014, identificam especialização e coadaptação como fatores que afetam a transferência entre camadas. Isso motiva validar onde cortar ou descongelar a rede.

Kornblith e colaboradores, no CVPR de 2019, examinam a relação entre desempenho no ImageNet e transferência. A configuração de treinamento importa. Uma melhoria na tarefa de origem não funciona como garantia universal de melhoria no destino.

A revisão de Plested, Phiri e Gedeon, publicada em 2026, organiza a escolha dos métodos em função das características da origem e do alvo. Isso sustenta começar com uma cabeça simples e explorar adaptação usando a validação, considerando tamanho e similaridade do alvo.

As implicações na última coluna são escolhas do nosso projeto informadas por essas evidências. Os trabalhos não validam automaticamente nosso bloco de corte nem demonstram que C deva vencer B.

ORIENTAÇÃO:
Selecione uma contribuição por trabalho e ligue-a à decisão experimental correspondente.

NOTAS E FONTES:
Evidências e decisões: Yosinski et al. (2014), especialização/coadaptação; Kornblith, Shlens e Le (2019), Do Better ImageNet Models Transfer Better?, CVPR, pp.2661-2671, versão final https://openaccess.thecvf.com/content_CVPR_2019/html/Kornblith_Do_Better_ImageNet_Models_Transfer_Better_CVPR_2019_paper.html; Plested et al. (2026), DOI 10.1007/s10462-026-11491-z. As implicações de protocolo são inferências do presente projeto, não garantias dos artigos.

## 27. Domain shift e transferência negativa (30:45–32:15)

FALA SUGERIDA:
Precisamos distinguir a perda usada para treinar da métrica usada para avaliar. Aqui, R T de g é a probabilidade de erro do classificador no destino. É um risco populacional de classificação. O conjunto de teste fornece apenas uma estimativa desse risco.

Definimos transferência negativa quando o risco do método com transferência supera o risco de um referencial sem transferência, sob uma comparação adequada. O delta positivo expressa piora. É necessário explicitar orçamento, métrica e variabilidade.

A sequência de imagens ilustra mudanças na aparência da entrada. A imagem térmica é simulada. Não executamos um experimento nessas modalidades e a figura não demonstra falha do modelo.

No próximo slide, vamos examinar uma perspectiva teórica para entender por que a similaridade e a compatibilidade das tarefas precisam entrar nessa análise.

ORIENTAÇÃO:
Defina primeiro risco de erro. Leia o sinal de delta. Indique que a térmica é simulada.

NOTAS E FONTES:
Domain shift significa que a distribuição de entradas no destino difere da origem. Pode envolver iluminação, sensores, fundos ou uma modalidade de imagem completamente diferente. Essa mudança pode tornar algumas características pouco úteis, mesmo que a rede continue produzindo um vetor numericamente válido.

Transferência negativa é uma piora atribuível à transferência em relação a um referencial adequado sem transferência. Para sustentar essa afirmação, precisamos definir a métrica, o orçamento e a variabilidade. Um resultado inferior de C a B em uma única amostra não basta para concluir que houve transferência negativa de maneira geral. Tampouco uma vitória de B sobre A após poucas épocas demonstra que A jamais poderia alcançar o mesmo desempenho.

Há também vieses herdados da origem e possível contaminação entre os dados de pré-treinamento e os dados do alvo. Não temos a lista completa de imagens usadas nos pesos nem identidades dos animais desta coleção. O controle local de hashes evita cópias exatas entre nossos splits, mas não resolve toda forma de vazamento.

No nosso caso, gatos e cães são próximos do conteúdo do ImageNet. Essa proximidade ajuda a demonstração didática e limita sua validade externa. O seminário deve explicitar essa escolha.

Fontes: Zhao et al. (2024), https://doi.org/10.1016/j.eswa.2023.122807. Plested et al. (2026), https://doi.org/10.1007/s10462-026-11491-z.

R_T(g)=Pr_(X,Y)~P_T[g(X) != Y] é risco populacional zero-um, distinto da BCE de treino. Delta=R_T(g_TL)-R_T(g_0)>0 indica transferência negativa frente a baseline sem transferência comparável. Não estimamos risco populacional exato. Complemento: Ben-David et al. (2010), DOI 10.1007/s10994-009-5152-4. O limite discutido exige espaço de rótulos comum e não se aplica diretamente à troca de tarefa aqui.

## 28. Condições teóricas de adaptação (32:15–34:15)

FALA SUGERIDA:
A definição de risco permite formular uma pergunta teórica: em que condições um classificador aprendido na origem pode apresentar baixo erro no destino? Uma resposta clássica aparece no trabalho de Ben-David e colaboradores.

A desigualdade projetada usa riscos populacionais em classificação binária. Ela exige espaços comuns de entrada e rótulo e uma classe de hipóteses definida. O erro no destino é limitado pelo erro de origem, por uma divergência entre distribuições percebida pela classe e por um termo de compatibilidade.

O termo de divergência verifica quanto pode mudar a discordância entre pares de classificadores quando passamos de um domínio ao outro. Lambda representa o menor erro conjunto que uma única hipótese da classe consegue obter nos dois domínios.

Se não houver uma hipótese que funcione bem em ambos, aproximar apenas as distribuições pode ser insuficiente. O limite deixa explícito por que similaridade das entradas, isoladamente, não resolve toda a questão.

Façamos uma pausa para reconhecer as hipóteses. A origem do nosso experimento tem classificação multiclasse e o destino tem uma cabeça binária. Não podemos aplicar diretamente esse limite sem alinhar os espaços de rótulo. Também não estimamos sua divergência nem lambda.

A expressão é a forma populacional. Um limite baseado em amostras requer termos adicionais de complexidade e confiança. O papel desse slide é oferecer uma perspectiva teórica para discutir condições, sem apresentar uma certificação do modelo. As definições completas dos termos estão no complemento matemático.

ORIENTAÇÃO:
Leia um termo por vez e explique seu papel. Reserve 25 segundos para a turma localizar as hipóteses e a limitação do caso ImageNet.

NOTAS E FONTES:
Ben-David et al. (2010), A theory of learning from different domains, Machine Learning79:151-175, DOI10.1007/s10994-009-5152-4. Forma populacional: R_T(g)<=R_S(g)+0.5d_HDeltaH+lambda. Espaços comuns, classificação binária, classe H definida. Versões empíricas precisam de termos de confiança/complexidade. Não estimamos os termos e não aplicamos o limite diretamente à troca de tarefa. URL https://link.springer.com/article/10.1007/s10994-009-5152-4. Na notação reduzida do slide, d identifica especificamente d_HDeltaH, definido no complemento.

## 29. Protocolo do experimento (34:15–36:00)

FALA SUGERIDA:
Preservamos os mesmos subconjuntos: 256 imagens de treino, 64 de validação e 128 de teste, com uma semente. O treino de A permite até 60 épocas, com BN de momentum 0,9. A parada começa a monitorar após 15 épocas e tem paciência de 12. Foram executadas 28 épocas; o checkpoint de menor perda de validação é o da época 6. B e C executaram 3 e 2 épocas.

Os orçamentos são diferentes. O objetivo desta revisão é corrigir a referência de A, não comparar sob custo igual. Checkpoints são escolhidos na validação, e o teste é avaliado depois de encerrar as três etapas.

O teste já havia sido inspecionado no piloto original. A revisão continua exploratória e não substitui uma avaliação final independente.

ORIENTAÇÃO:
Distinguir épocas máximas, épocas executadas e checkpoint escolhido. Ressaltar que o teste foi reutilizado nesta revisão exploratória.

NOTAS E FONTES:
Execução classroom_bn_v1, configuração configs/classroom.yaml. Épocas executadas 28/3/2; melhor época de A 6. BN A=0,9; B/C fixas. Mesmo manifesto do piloto. Comparação com orçamentos distintos e teste reutilizado. Fontes: results/metrics/config.yaml, environment.json, históricos e predições. Piloto original preservado em results/archive/pilot_20261020.

## 30. Implementação e rastreabilidade (36:00–36:45)

FALA SUGERIDA:
O código precisa registrar as decisões do protocolo. Em B, carregamos ImageNet, congelamos e compilamos. Em C, carregamos B, liberamos o topo e recompilamos com novo Adam.

A configuração, as versões e o hardware identificam o ambiente. O manifesto e os hashes identificam os dados e suas divisões. O hash do checkpoint pai conecta C a B.

A validação escolhe o checkpoint. O teste usa os mesmos exemplos para os três modelos e permanece reservado para o final. Esses registros permitem auditar a execução, respeitando as limitações de reprodução entre dispositivos e versões.

ORIENTAÇÃO:
Percorra configuração, manifesto e checkpoint pai. Relacione cada registro à decisão que ele permite auditar.

NOTAS E FONTES:
Fontes locais: configs/experiment.yaml, src/models.py, src/train.py, results/metrics/environment.json, split_manifest.csv e summary.json. Guia Keras https://keras.io/guides/transfer_learning/. A execução usa TensorFlow2.20 e Keras3.11.3 na CPU registrada.

## 31. Laboratório interativo no Google Colab (36:45–38:00)

FALA SUGERIDA:
Vamos abrir o notebook já preparado no Colab. A turma começa com uma hipótese: qual estratégia deve adaptar-se mais rapidamente com poucos rótulos? Registro uma escolha antes de mostrar os resultados.

O controle A, B ou C mostra quais pesos aprendem. Depois escolho uma única imagem, comum aos três checkpoints. Antes de revelar a classe, comparamos as saídas e explicamos uma eventual discordância. Essa escolha é um exemplo para discussão; as conclusões vêm do conjunto de teste.

A exploração consulta o resultado revisado. Um treinamento novo é opcional e fica identificado separadamente. Para esta apresentação, o ambiente e as fotografias já estão preparados.

ORIENTAÇÃO:
Antes da aula, executar as células e confirmar as fotografias. Abrir o notebook neste slide; registrar uma hipótese e alternar os pesos aprendidos. Reservar a escolha da imagem para o próximo slide.

NOTAS E FONTES:
Notebook notebooks/transfer_learning_demo.ipynb. Interação Python com ipywidgets; resultados e código leve incorporados. BAIXAR_FOTOS=True obtém o ZIP oficial e verifica SHA-256; EXECUTAR_TREINO=False por padrão. Os resultados consultados são do piloto real, sem novo treinamento. Pré-preparação e download ficam fora do tempo da exposição. Guia: docs/classroom_demo.md. Documentação: https://ipywidgets.readthedocs.io/en/stable/ ; https://www.tensorflow.org/tutorials/images/transfer_learning.

O notebook agora usa classroom_bn_revision e compara a saída constante do piloto com as saídas de A corrigido.

## 32. Limiar de decisão e pesos da rede (38:00–39:15)

FALA SUGERIDA:
A saída sigmoid representa o escore para cão. O limiar transforma esse número em uma decisão binária. Vou mover o controle mantendo a imagem e o checkpoint: a decisão pode mudar, embora nenhum peso tenha sido atualizado.

Agora revelamos a classe real. Isso permite discutir acertos e erros do exemplo, mas não escolher um limiar com base no teste. As métricas arquivadas usam sempre zero vírgula cinco. Uma política diferente precisa ser escolhida na validação e avaliada depois em dados reservados.

Há duas mudanças distintas: ajustar pesos muda a função que produz o escore; ajustar o limiar muda a regra aplicada ao escore. Também não devemos ler a sigmoid como probabilidade necessariamente calibrada.

ORIENTAÇÃO:
No notebook, escolher a mesma imagem, mover o limiar de 0,50 para outro valor e revelar a classe. Voltar a 0,50. Nos próximos slides, usar as tabelas e os controles do conjunto como apoio à explicação.

NOTAS E FONTES:
Definição da regra binária do classificador do projeto: cão é a classe positiva. O controle varia apenas a regra; usa predições reais já arquivadas, sem inferência ou treino novos. Métricas oficiais e seleção de checkpoint não mudam. A apresentação não estima calibração. A imagem inicial destaca uma discordância B/C para fins didáticos e não é amostra aleatória representativa.

## 33. Resultados da execução revisada (39:15–40:45)

FALA SUGERIDA:
Os três checkpoints foram avaliados nas mesmas 128 imagens. A acertou 64, com acurácia de 50,0 por cento; B acertou 118 e C acertou 121.

No piloto original, A produzia exatamente 0,498310387 em todas as imagens. Agora suas saídas vão de 0,2763 a 0,8877, com 128 valores distintos. Isso resolve a saída constante; a acurácia informa se a variação corresponde a decisões corretas.

O resultado de A usa mais épocas e outra política de atualização das estatísticas de BN. Uma execução, com teste reutilizado, não permite atribuir toda a diferença ao pré-treinamento nem estabelecer superioridade geral.

ORIENTAÇÃO:
Comparar com o piloto preservado no diagnóstico do notebook. Separar diversidade de saídas, acertos e condições de treinamento.

NOTAS E FONTES:
Resultados reais em results/metrics/summary.json e arquivos de predições. {"rows": [{"experiment": "A", "parent": null, "run_kind": "classroom_bn_revision", "epochs_run": 28, "best_epoch": 6, "learning_rate": 0.001, "stage_training_seconds": 389.01616410003044, "cumulative_training_seconds": 389.01616410003044, "total_params": 2259265, "trainable_params": 2225153, "checkpoint_sha256": "19ed39b436d5b049970c315aa26eb05ffe25b5f4ee07b0ef7f50fe03ae9af99c", "parent_checkpoint_sha256": null, "trainable_base_layers": ["Conv1", "bn_Conv1", "expanded_conv_depthwise", "expanded_conv_depthwise_BN", "expanded_conv_project", "expanded_conv_project_BN", "block_1_expand", "block_1_expand_BN", "block_1_depthwise", "block_1_depthwise_BN", "block_1_project", "block_1_project_BN", "block_2_expand", "block_2_expand_BN", "block_2_depthwise", "block_2_depthwise_BN", "block_2_project", "block_2_project_BN", "block_3_expand", "block_3_expand_BN", "block_3_depthwise", "block_3_depthwise_BN", "block_3_project", "block_3_project_BN", "block_4_expand", "block_4_expand_BN", "block_4_depthwise", "block_4_depthwise_BN", "block_4_project", "block_4_project_BN", "block_5_expand", "block_5_expand_BN", "block_5_depthwise", "block_5_depthwise_BN", "block_5_project", "block_5_project_BN", "block_6_expand", "block_6_expand_BN", "block_6_depthwise", "block_6_depthwise_BN", "block_6_project", "block_6_project_BN", "block_7_expand", "block_7_expand_BN", "block_7_depthwise", "block_7_depthwise_BN", "block_7_project", "block_7_project_BN", "block_8_expand", "block_8_expand_BN", "block_8_depthwise", "block_8_depthwise_BN", "block_8_project", "block_8_project_BN", "block_9_expand", "block_9_expand_BN", "block_9_depthwise", "block_9_depthwise_BN", "block_9_project", "block_9_project_BN", "block_10_expand", "block_10_expand_BN", "block_10_depthwise", "block_10_depthwise_BN", "block_10_project", "block_10_project_BN", "block_11_expand", "block_11_expand_BN", "block_11_depthwise", "block_11_depthwise_BN", "block_11_project", "block_11_project_BN", "block_12_expand", "block_12_expand_BN", "block_12_depthwise", "block_12_depthwise_BN", "block_12_project", "block_12_project_BN", "block_13_expand", "block_13_expand_BN", "block_13_depthwise", "block_13_depthwise_BN", "block_13_project", "block_13_project_BN", "block_14_expand", "block_14_expand_BN", "block_14_depthwise", "block_14_depthwise_BN", "block_14_project", "block_14_project_BN", "block_15_expand", "block_15_expand_BN", "block_15_depthwise", "block_15_depthwise_BN", "block_15_project", "block_15_project_BN", "block_16_expand", "block_16_expand_BN", "block_16_depthwise", "block_16_depthwise_BN", "block_16_project", "block_16_project_BN", "Conv_1", "Conv_1_bn"], "bn_momentum": [0.9], "early_stopping_start_from_epoch": 15, "early_stopping_patience": 12, "train_accuracy": 0.58203125, "train_loss": 0.6757785081863403, "validation_accuracy": 0.53125, "validation_loss": 0.7388503551483154, "test_accuracy": 0.5, "test_precision": 0.5, "test_recall": 0.84375, "test_f1": 0.627906976744186, "test_confusion_matrix": [[10, 54], [10, 54]], "test_classification_report": {"cat": {"precision": 0.5, "recall": 0.15625, "f1-score": 0.23809523809523808, "support": 64.0}, "dog": {"precision": 0.5, "recall": 0.84375, "f1-score": 0.627906976744186, "support": 64.0}, "accuracy": 0.5, "macro avg": {"precision": 0.5, "recall": 0.5, "f1-score": 0.4330011074197121, "support": 128.0}, "weighted avg": {"precision": 0.5, "recall": 0.5, "f1-score": 0.4330011074197121, "support": 128.0}}, "n_train": 256, "n_validation": 64, "n_test": 128}, {"experiment": "B", "parent": null, "run_kind": "classroom_bn_revision", "epochs_run": 3, "best_epoch": 3, "learning_rate": 0.001, "stage_training_seconds": 16.7220009000157, "cumulative_training_seconds": 16.7220009000157, "total_params": 2259265, "trainable_params": 1281, "checkpoint_sha256": "6c2156c8be8f55da4b669b74d867ccef7548651e0ff5ed9f31dcb1e9acace4b6", "parent_checkpoint_sha256": null, "trainable_base_layers": [], "bn_momentum": [0.999], "early_stopping_start_from_epoch": 0, "early_stopping_patience": 3, "train_accuracy": 0.97265625, "train_loss": 0.13672496378421783, "validation_accuracy": 0.953125, "validation_loss": 0.1340380162000656, "test_accuracy": 0.921875, "test_precision": 0.9354838709677419, "test_recall": 0.90625, "test_f1": 0.9206349206349206, "test_confusion_matrix": [[60, 4], [6, 58]], "test_classification_report": {"cat": {"precision": 0.9090909090909091, "recall": 0.9375, "f1-score": 0.9230769230769231, "support": 64.0}, "dog": {"precision": 0.9354838709677419, "recall": 0.90625, "f1-score": 0.9206349206349206, "support": 64.0}, "accuracy": 0.921875, "macro avg": {"precision": 0.9222873900293255, "recall": 0.921875, "f1-score": 0.9218559218559219, "support": 128.0}, "weighted avg": {"precision": 0.9222873900293255, "recall": 0.921875, "f1-score": 0.9218559218559219, "support": 128.0}}, "n_train": 256, "n_validation": 64, "n_test": 128}, {"experiment": "C", "parent": "B", "run_kind": "classroom_bn_revision", "epochs_run": 2, "best_epoch": 2, "learning_rate": 1e-05, "stage_training_seconds": 13.33965730003547, "cumulative_training_seconds": 30.06165820005117, "total_params": 2259265, "trainable_params": 1664641, "checkpoint_sha256": "74e89637d6bfdad1d72991d3b3260ccca305d010260a5e1815894acb83ebb049", "parent_checkpoint_sha256": "6c2156c8be8f55da4b669b74d867ccef7548651e0ff5ed9f31dcb1e9acace4b6", "trainable_base_layers": ["block_13_expand", "block_13_depthwise", "block_13_project", "block_14_expand", "block_14_depthwise", "block_14_project", "block_15_expand", "block_15_depthwise", "block_15_project", "block_16_expand", "block_16_depthwise", "block_16_project", "Conv_1"], "bn_momentum": [0.999], "early_stopping_start_from_epoch": 0, "early_stopping_patience": 3, "train_accuracy": 0.99609375, "train_loss": 0.03684365749359131, "validation_accuracy": 0.96875, "validation_loss": 0.06110608950257301, "test_accuracy": 0.9453125, "test_precision": 0.9384615384615385, "test_recall": 0.953125, "test_f1": 0.9457364341085271, "test_confusion_matrix": [[60, 4], [3, 61]], "test_classification_report": {"cat": {"precision": 0.9523809523809523, "recall": 0.9375, "f1-score": 0.9448818897637795, "support": 64.0}, "dog": {"precision": 0.9384615384615385, "recall": 0.953125, "f1-score": 0.9457364341085271, "support": 64.0}, "accuracy": 0.9453125, "macro avg": {"precision": 0.9454212454212454, "recall": 0.9453125, "f1-score": 0.9453091619361533, "support": 128.0}, "weighted avg": {"precision": 0.9454212454212454, "recall": 0.9453125, "f1-score": 0.9453091619361533, "support": 128.0}}, "n_train": 256, "n_validation": 64, "n_test": 128}], "probabilities": [{"min": 0.27634456753730774, "max": 0.887719452381134, "distinct": 128}, {"min": 0.0025316851679235697, "max": 0.9896055459976196, "distinct": 128}, {"min": 0.0003377099346835166, "max": 0.9995918869972229, "distinct": 128}], "epochs": "28/3/2", "correct": [64, 118, 121], "cost_axis_max": 400}

DADOS DA EXECUÇÃO:
[
  {
    "experiment": "A",
    "accuracy": 0.5,
    "f1": 0.627906976744186,
    "stage_s": 389.01616410003044,
    "cumulative_s": 389.01616410003044,
    "params": 2225153
  },
  {
    "experiment": "B",
    "accuracy": 0.921875,
    "f1": 0.9206349206349206,
    "stage_s": 16.7220009000157,
    "cumulative_s": 16.7220009000157,
    "params": 1281
  },
  {
    "experiment": "C",
    "accuracy": 0.9453125,
    "f1": 0.9457364341085271,
    "stage_s": 13.33965730003547,
    "cumulative_s": 30.06165820005117,
    "params": 1664641
  }
]
CPU: Intel64 Family 6 Model 170 Stepping 4, GenuineIntel

## 34. O que as matrizes de confusão mostram (40:45–42:00)

FALA SUGERIDA:
As matrizes mostram as contagens por classe. A acertou 64 de 128; B, 118; e C, 121. A decisão continua usando limiar 0,5 e cão como positivo.

A matriz de A revisado deve ser lida como resultado do checkpoint escolhido pela validação, não como um ajuste de limiar feito no teste. As predições individuais permitem verificar quais imagens cada estratégia acertou. Contagens agregadas, sozinhas, não revelam o pareamento dos erros.

A comparação é descritiva para esta execução. O teste já inspecionado e uma única semente limitam a interpretação.

ORIENTAÇÃO:
Ler uma linha e uma coluna. Verificar no notebook a mesma imagem nos três modelos.

NOTAS E FONTES:
Matrizes reais: [[[10, 54], [10, 54]], [[60, 4], [6, 58]], [[60, 4], [3, 61]]]. Linhas reais, colunas previstas; gato=0, cão=1. Não houve otimização do limiar pelo teste.

## 35. Custo local e parâmetros treináveis (42:00–43:15)

FALA SUGERIDA:
O tempo local de fit foi 389,0 segundos em A e 16,7 em B. C acrescentou 13,3 depois de B, acumulando 30,1 segundos.

Os tempos incluem validação, diagnóstico de dispersão, tracing e gravação de checkpoints. Download, pré-treinamento externo e avaliação final ficam fora. Os orçamentos de épocas diferem, e esta não é uma medição repetida sob carga isolada.

A comparação descreve o custo para obter estes checkpoints. Parâmetros treináveis e tempo medem coisas diferentes; a base congelada continua calculando características.

ORIENTAÇÃO:
Explicar por que A tem um orçamento maior e por que C acumula B. Não interpretar a razão de tempos como benchmark universal.

NOTAS E FONTES:
Tempos reais em summary.json, incluindo o callback adicional de monitoramento da validação. [{"experiment": "A", "epochs_run": 28, "stage_training_seconds": 389.01616410003044, "cumulative_training_seconds": 389.01616410003044}, {"experiment": "B", "epochs_run": 3, "stage_training_seconds": 16.7220009000157, "cumulative_training_seconds": 16.7220009000157}, {"experiment": "C", "epochs_run": 2, "stage_training_seconds": 13.33965730003547, "cumulative_training_seconds": 30.06165820005117}]

## 36. Validade e próximos experimentos (43:15–44:00)

FALA SUGERIDA:
A revisão corrige a saída constante de A, mas mantém limitações: poucos dados rotulados, uma semente, orçamentos diferentes e políticas distintas de BN. O teste foi reutilizado após o diagnóstico e não representa uma avaliação final intocada.

O próximo estudo deve definir o orçamento comparativo, repetir sementes e reservar uma nova avaliação independente. Também devemos variar o tamanho do treino mantendo os critérios de seleção explícitos e testar destinos mais distantes do ImageNet.

ORIENTAÇÃO:
Destaque uma limitação da otimização e uma da generalização. Evite abrir um debate longo antes da conclusão.

NOTAS E FONTES:
Limitações efetivas da revisão classroom_bn_revision: teste reutilizado, uma semente e orçamento computacional diferente entre estratégias. Não é estudo fatorial de BN versus pré-treinamento. As mudanças de A foram motivadas pelo diagnóstico do piloto, sem seleção de checkpoint por acurácia de teste.

## 37. Conclusões e próximos experimentos (44:00–45:00)

FALA SUGERIDA:
Retomando a pergunta inicial, o que transferimos são parâmetros de uma representação aprendida, e seu benefício depende da tarefa de destino. Na extração, ajustamos uma decisão sobre a base fixa. No ajuste fino, também liberamos parte da representação.

A matemática identificou as variáveis de cada estratégia e as condições de alguns argumentos teóricos. A literatura motivou decisões que precisam ser validadas no alvo. O experimento tornou essas decisões concretas e registrou resultados exploratórios, diagnóstico da BN e custos acumulados.

A conclusão é condicional ao protocolo e aos dados. O material acompanha código, predições, bibliografia e derivações para permitir examinar as escolhas e ampliar o estudo. Obrigado.

ORIENTAÇÃO:
Retome as perguntas de pesquisa do slide 13. Encerre aos 45 minutos e abra a discussão.

NOTAS E FONTES:
Retome as distinções essenciais: a extração de características treina uma nova decisão sobre uma base fixa. O ajuste fino continua esse processo e permite adaptar parte da base. Preservar Batch Normalization e recompilar após alterar trainable são decisões de implementação que afetam a validade do experimento.

O estudo de caso entrega código executável, manifesto, versões, curvas e métricas obtidas em um piloto. Esse material sustenta uma discussão sobre adaptação rápida, mas não uma conclusão geral sobre o melhor método. O treinamento acumulado deve acompanhar qualquer comparação de custo entre B e C.

Como próximos experimentos, executaríamos o perfil principal, repetiríamos sementes, variaríamos apenas o tamanho do treino e acompanharíamos a estabilização de A na validação. Outro eixo seria testar um alvo com maior mudança de domínio. Esses são trabalhos futuros, não resultados realizados.

As referências recentes de Iman, Zhao e Plested organizam a revisão. Pan e Yang dão a base histórica e Sandler fundamenta MobileNetV2. O BibTeX completo e o registro de verificação estão no repositório. A data de uma edição pode diferir do ano no DOI ou de um preprint anterior.

Fontes: presentation/references.bib e docs/bibliography_verification.md.

A formulação, a leitura da literatura e os números do piloto têm papéis distintos. O complemento oferece derivação da Hessiana da cabeça e limite populacional de adaptação sob hipóteses próprias. Ben-David et al. (2010), https://doi.org/10.1007/s10994-009-5152-4.

