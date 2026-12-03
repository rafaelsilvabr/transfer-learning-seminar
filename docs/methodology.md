# Protocolo experimental

## Revisão efetivamente executada

`configs/classroom.yaml` mantém 256/64/128 imagens e a semente 42. A usa
momentum de BN 0,9, até 60 épocas, monitoramento da validação, warmup de 15
e paciência 12. Foram executadas 28 épocas, com o melhor checkpoint na época 6;
B/C usam 3/2 épocas. Checkpoint e parada têm critérios distintos: a perda
mínima é considerada em todas as épocas pelo ModelCheckpoint.

O diagnóstico motivou duas mudanças conjuntas em A, sem ablação. As saídas
deixaram de ser constantes, mas sua acurácia de teste continuou em 50%.
A comparação tem orçamentos diferentes e reutiliza o teste já inspecionado.
Logo, é uma revisão exploratória; não permite uma afirmação confirmatória
de superioridade ou atribuição causal isolada à inicialização.

O piloto original e seus fontes estão em `results/archive/pilot_20261020`.
As configurações originais descritas abaixo permanecem como referência de
perfis; os resultados atuais correspondem ao protocolo revisado acima.

## Pergunta e unidade de comparação

Quanto a inicialização no ImageNet e o ajuste parcial da base alteram o desempenho
e o custo local de uma MobileNetV2 em classificação binária de gatos e cães?
Hipótese de trabalho: representações pré-treinadas ajudam quando há poucos dados
rotulados. O ganho de C sobre B depende da configuração e deve ser medido.
Não fixamos a conclusão antes do experimento.

| Etapa | Inicialização | Treinamento | Taxa inicial de aprendizado |
|---|---|---|---|
| A | Aleatória | Base inteira e cabeça, BN em treinamento | 10⁻³ |
| B | ImageNet | Só cabeça, base congelada e BN em inferência | 10⁻³ |
| C | Melhor checkpoint de B por validation loss | Cabeça e blocos superiores desde `block_13_expand`, BN congelada | 10⁻⁵ |

Todas usam MobileNetV2 `include_top=False`, multiplicador de largura 1, Global
Average Pooling, Dropout 0,2 e Dense de uma saída sigmoid. A entrada RGB permanece
em [0,255] no dataset. O modelo aplica `x / 127.5 - 1` uma única vez. Não
normalizar novamente no notebook. A resolução de referência é 160×160 e é a mesma
nas três etapas de uma execução. O smoke usa 96×96 nas três etapas.

## Dados e separação

Fonte: ZIP `cats_and_dogs_filtered` do tutorial oficial TensorFlow, com 3.000
imagens antes da auditoria. O endereço `mledu-datasets` retornou HTTP 403 na
validação de 20/10/2026. Usamos a cópia no bucket público `tensorflow-1-public/course2`,
com SHA-256 fixado no código e registrado nos resultados. Esse subconjunto **não é o benchmark completo de
25.000 imagens nem a versão TFDS**. Reunimos os diretórios originais de treino
e validação e criamos novas divisões estratificadas 70%/15%/15%, com semente 42.
O teste é um holdout criado pelo projeto, sem status de teste oficial externo.

Antes da divisão, Pillow verifica a leitura. O scanner calcula SHA-256 de bytes e
dos pixels RGB (incluindo dimensão, após orientação EXIF) e elimina duplicatas
exatas. Rótulos conflitantes em duplicatas interrompem a execução. Quase
duplicatas, animais repetidos e cenas relacionadas exigem auditoria adicional.
Não alegamos separação por identidade do animal, indisponível na fonte.

A divisão integral antecede a seleção dos subconjuntos. Assim, mudar apenas
`max_train` não desloca imagens entre treino, validação e teste. O manifesto
registra caminho relativo, classe, hashes, split e indicador `selected`. Os três
experimentos recebem exatamente o mesmo manifesto. O ZIP e o manifesto têm hash
registrado nos metadados. Os rótulos são 0=gato e 1=cão.

Imagens são redimensionadas diretamente com interpolação bilinear e antialias.
Essa transformação pode distorcer a proporção dos objetos, uma limitação comum
às três condições. Flip horizontal, rotação até 0,05 volta e zoom até 10% atuam
somente no treino. O Keras desliga essas camadas e o dropout na inferência.
Não armazenamos augmentation em cache.

## Seleção de modelos e teste

Adam, entropia cruzada binária, EarlyStopping por `val_loss`, paciência configurável
e checkpoint do menor `val_loss`. A e B têm até 10 épocas no perfil principal.
C tem até 5 épocas adicionais. O piloto usa 3/3/2, sem evidência de convergência.
Os históricos de treino incluem augmentation e dropout. Já a acurácia de treino
na tabela final é recalculada em modo de inferência, sem augmentation. Isso
explica diferenças entre a tabela e a última época da curva.

O código carrega explicitamente o melhor checkpoint de B antes de descongelar.
Mudar `trainable` não modifica os pesos imediatamente. C usa a mesma instância e
um novo Adam com taxa menor, após recompilação. O hash do checkpoint pai aparece
no registro de C. `base(x, training=False)` permanece fixo em B/C e todas as BN
permanecem não treináveis em C, preservando estatísticas móveis e parâmetros afins.
Em A, BN aprende normalmente. Logo, a comparação inclui esse protocolo próprio
da transferência e não isola apenas a inicialização.

Só após encerrar A, B e C, o pipeline avalia os três checkpoints no teste. O
limiar 0,5 é fixado previamente. Precision, recall e F1 usam **cão como classe
positiva**; o relatório JSON também inclui métricas por classe. A matriz usa
linhas=reais, colunas=preditas, ordem [gato,cão]. Não selecionar épocas, limiares
ou hiperparâmetros com base nesse teste. Se a apresentação motivar ajustes,
tratá-los como nova pesquisa e reservar outro teste final.

## Custo e comparabilidade

Medimos tempo de parede de `model.fit`, incluindo validação, tracing inicial e
escrita dos checkpoints. Excluímos download, montagem do dataset, construção da
rede e avaliação final. Tempos são locais, sujeitos a carga da máquina e ao
backend. Não são medidas de FLOPs, energia ou latência de produção.

Reportamos tempo da etapa e tempo acumulado. Para C, **T(C)=T(B)+T(ajuste fino)**.
O pré-treinamento do ImageNet é um custo externo amortizado, fora dessa medição.
B ainda executa forward pass da base a cada minibatch porque há augmentation
online. Não usamos features pré-computadas. Todas as condições mantêm a mesma
arquitetura de inferência, embora tenham quantidades distintas de parâmetros
treináveis. Contagens excluem slots do otimizador e incluem os pesos de BN.

Igualar número de épocas não iguala custo, nem garante convergência comparável.
A pode precisar de muito mais épocas e dados. B e C dispõem de supervisão
externa do ImageNet. Um teste reduzido favorece observar adaptação rápida e
não estima a melhor performance possível do treinamento do zero.

## Reprodutibilidade e validade

`set_random_seed`, seeds nas camadas aleatórias, operações determinísticas e
ordenação estável reduzem variação. Registramos Python, versões das dependências,
CPU, dispositivos, build TensorFlow, configuração e hashes dos fontes. A lista
completa de pacotes do ambiente validado acompanha a entrega. Ainda pode haver
diferenças entre CPU/GPU, versões de drivers, CUDA/cuDNN, instruções numéricas,
paralelismo e implementações. Não prometemos igualdade bit a bit entre ambientes.

Limitações: execução com uma única semente, conjunto pequeno, ausência de
intervalos de confiança ou testes de significância, ajuste insuficiente de A,
possíveis quase duplicatas, classes próximas de ImageNet e possível sobreposição
desconhecida com dados de pré-treinamento. Um conjunto de teste pequeno não
autoriza conclusões universais nem sobre transferência negativa em outros domínios.

Para um estudo ampliado: pré-registrar o orçamento e a métrica principal, repetir
com pelo menos 3–5 sementes mantendo o teste, variar somente o tamanho do treino,
informar média e dispersão, comparar também sob orçamento de tempo e realizar
auditoria de quase duplicatas. Treinar A até estabilizar na validação. Investigar
domain shift com outro dataset e fonte apropriada, sem extrapolar deste caso.

## Fundamentação

Pan e Yang (2010) formalizam domínios e tarefas. As revisões de Iman et al. (2023)
e Zhao et al. (2024) contextualizam a reutilização de representações. Plested et al.
(2026) discutem sua relação com o tamanho e a similaridade do alvo. Sandler et al.
(2018) fundamentam a arquitetura. O guia oficial Keras orienta a recompilação e
o tratamento especial de Batch Normalization. Metadados em
[`bibliography_verification.md`](bibliography_verification.md).
