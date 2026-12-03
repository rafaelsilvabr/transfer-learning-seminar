# Verificação bibliográfica

Consulta em **20/10/2026**, diretamente às páginas editoriais e à documentação oficial.
Os artigos de revisão são referências acadêmicas. Os guias Keras/TensorFlow são
fontes de implementação, não artigos revisados por pares.

| Referência | Dados verificados | Disponibilidade |
|---|---|---|
| Iman, Arabnia e Rasheed (2023) | *Technologies* 11(2), artigo 40. DOI [10.3390/technologies11020040](https://doi.org/10.3390/technologies11020040) | Artigo editorial MDPI em acesso aberto. A página foi identificada na busca, mas a abertura direta retornou HTTP 429 nesta consulta. |
| Zhao et al. (2024) | Zehui Zhao, Laith Alzubaidi, Jinglan Zhang, Ye Duan e Yuantong Gu. *Expert Systems with Applications* 242, 122807. Edição de 15/05/2024. DOI [10.1016/j.eswa.2023.122807](https://doi.org/10.1016/j.eswa.2023.122807) | Página ScienceDirect identifica Review e acesso aberto. Conteúdo editorial recuperado pela busca, abertura direta bloqueada por HTTP 403. Não interpretar o “2023” do DOI como data da edição. |
| Plested, Phiri e Gedeon (2026) | *Artificial Intelligence Review* 59, artigo 100. Publicação em 29/01/2026, versão de registro em 11/02/2026. DOI [10.1007/s10462-026-11491-z](https://doi.org/10.1007/s10462-026-11491-z) | Página Springer e texto integral disponíveis, licença CC BY 4.0. A versão de periódico tem três autores; o preprint de 2022 não deve substituir esses metadados. |
| Pan e Yang (2010) | *IEEE TKDE* 22(10), 1345–1359. Edição de outubro/2010, publicação antecipada em 16/10/2009. DOI [10.1109/TKDE.2009.191](https://doi.org/10.1109/TKDE.2009.191) | Metadados e resumo na IEEE Xplore. Não pressupomos acesso aberto ao texto integral. |
| Sandler et al. (2018) | CVPR, 4510–4520. DOI [10.1109/CVPR.2018.00474](https://doi.org/10.1109/CVPR.2018.00474) | PDF dos proceedings disponível no portal oficial da CVF. |

Não atribuímos à revisão de 2026 uma garantia universal contra transferência negativa.
Suas recomendações sobre similaridade, tamanho do alvo e hiperparâmetros orientam a
discussão de limites. O caso Cats vs. Dogs é deliberadamente próximo de ImageNet e
não permite generalizar resultados a outros domínios.

## Ampliação acadêmica em 19/11/2026

| Referência | Metadados e disponibilidade verificados | Uso |
|---|---|---|
| Yosinski, Clune, Bengio e Lipson (2014) | *Advances in Neural Information Processing Systems* 27, 3320–3328. [Proceedings oficiais](https://proceedings.neurips.cc/paper_files/paper/2014/hash/532a2f85b6977104bc93f8580abbb330-Abstract.html), resumo e PDF públicos. Não foi atribuído um DOI de periódico ao artigo de conferência. | Transferibilidade entre camadas, especialização e coadaptação. |
| Kornblith, Shlens e Le (2019) | CVPR 2019, 2661–2671. [Página oficial CVF](https://openaccess.thecvf.com/content_CVPR_2019/html/Kornblith_Do_Better_ImageNet_Models_Transfer_Better_CVPR_2019_paper.html). Metadados e texto final recuperados na consulta; nova abertura em 19/11 retornou HTTP 403, mas o índice do portal confirmou a referência. A resolução editorial do DOI não ficou disponível, por isso o BibTeX conserva a URL canônica sem completar esse campo. | Relação entre desempenho na origem e transferência, dependente da configuração. |
| Ioffe e Szegedy (2015) | ICML, PMLR 37, 448–456. [Página e BibTeX oficiais](https://proceedings.mlr.press/v37/ioffe15.html), acesso aberto. O registro PMLR não fornece DOI. | Equação e estados da Batch Normalization. |
| Ben-David et al. (2010) | *Machine Learning* 79, 151–175. DOI [10.1007/s10994-009-5152-4](https://doi.org/10.1007/s10994-009-5152-4). Página Springer e PDF públicos. Publicação online: 23/10/2009. Autores conferidos na página editorial. | Limite populacional de adaptação de domínio no complemento, com hipóteses explicitadas. |

A página de Plested et al. foi novamente consultada e confirmou edição de 2026,
autores e publicação em 29/01/2026. Nos trabalhos de conferência sem DOI confirmado,
a ausência do campo é deliberada. Em Kornblith et al., a versão final CVPR é a
referência, evitando combinar números de resumos de versões anteriores. Não
reproduzimos correlações específicas no slide. As decisões do nosso protocolo
inspiradas pelos artigos são apresentadas como inferências do projeto.

## Casos de aplicação incluídos em 19/11/2026

| Referência | Verificação e disponibilidade | Uso introdutório |
|---|---|---|
| Kermany et al. (2018) | *Cell* 172(5), 1122–1131.e9, 22/02/2018. DOI [10.1016/j.cell.2018.02.010](https://doi.org/10.1016/j.cell.2018.02.010). [Registro editorial](https://www.sciencedirect.com/science/article/pii/S0092867418301545) recuperado pela busca, incluindo a transferência de ImageNet para OCT. A abertura direta retornou HTTP 403. O BibTeX abrevia a lista extensa de autores. | Classificação de exames de retina como exemplo de destino especializado. Sem métricas reproduzidas ou alegação de validade clínica geral. |
| Mohanty, Hughes e Salathé (2016) | *Frontiers in Plant Science* 7, 1419, 22/09/2016. DOI [10.3389/fpls.2016.01419](https://doi.org/10.3389/fpls.2016.01419). [Página primária e texto](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2016.01419/full) recuperados na busca; acesso direto oscilou com timeout. | Transferência de CNNs ImageNet para classes de folhas. O estudo também diferencia resultados em coleta controlada e imagens externas. |
| Jean et al. (2016) | *Science* 353(6301), 790–794, 19/08/2016. DOI [10.1126/science.aaf7894](https://doi.org/10.1126/science.aaf7894). [PDF primário no site de coautor](https://wmadavis.com/papers/JeanEtAl2016.pdf) aberto e conferido. A cópia Stanford retornou timeout. | Tarefa intermediária de luminosidade noturna e características para estimar indicadores com supervisão de pesquisas. Sem importar métricas para o piloto local. |

São exemplos de aplicação publicados e anteriores às revisões recentes usadas
no seminário. Os fluxos são sínteses didáticas dos estudos, não reproduções de
suas arquiteturas completas. A imagem panorâmica foi gerada para a aula e não
contém amostras ou figuras desses trabalhos.

## Mercado financeiro e redes móveis, consulta em 19/11/2026

| Referência | Metadados e acesso verificados | Uso e distinções |
|---|---|---|
| Jiang, Kelly e Xiu (2023) | *(Re-)Imag(in)ing Price Trends*, *The Journal of Finance* 78(6), 3193–3249. DOI [10.1111/jofi.13268](https://doi.org/10.1111/jofi.13268). [Página editorial Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1111/jofi.13268) e PDF do periódico hospedado em Yale consultados. Primeira publicação online: 02/08/2023. Edição: dezembro/2023. | Seção V.A: CNN estimada nos EUA aplicada a imagens de preço/volume de outros mercados sem retreinar os pesos. É transferência direta, distinta da extração e do fine-tuning do piloto. Não reproduzimos números de retorno ou Sharpe. |
| Wu et al. (2022) | *Deep Transfer Learning Across Cities for Mobile Traffic Prediction*, *IEEE/ACM Transactions on Networking* 30(3), 1255–1267. DOI [10.1109/TNET.2021.3136707](https://doi.org/10.1109/TNET.2021.3136707). [Registro institucional primário](https://experts.azregents.edu/en/publications/deep-transfer-learning-across-cities-for-mobile-traffic-predictio/) conferido, com autores, resumo e BibTeX. Edição: 01/06/2022. A resolução editorial do DOI não ficou acessível na ferramenta; não afirmamos acesso ao texto integral. | CCTP: conhecimento espaço-temporal da cidade com muitos dados, adaptação entre distribuições e transferência entre grupos para previsão em cidade com poucos dados. Trata-se de tráfego de rede celular. O diagrama resume o método, sem equipará-lo ao congelamento da MobileNetV2. |

## Rótulos e supervisão, consulta em 02/12/2026

- Chen, Kornblith, Norouzi e Hinton (2020), *A Simple Framework for Contrastive Learning of Visual Representations*, ICML/PMLR 119, 1597–1607. Autores, edição, páginas e distinção entre pré-treinamento sem rótulos e avaliação supervisionada conferidos nos [proceedings](https://proceedings.mlr.press/v119/chen20j.html).
- Sohn et al. (2020), *FixMatch: Simplifying Semi-Supervised Learning with Consistency and Confidence*, NeurIPS 33. Autores e mecanismo de consistência/pseudorrótulos conferidos no [registro oficial](https://proceedings.neurips.cc/paper/2020/hash/06964dce9addb1c5cb5d6e3d9838f733-Abstract.html).
- Radford et al. (2021), *Learning Transferable Visual Models From Natural Language Supervision*, ICML/PMLR 139, 8748–8763. Autores, edição e transferência zero-shot por descrição das classes conferidos nos [proceedings](https://proceedings.mlr.press/v139/radford21a.html).

Essas referências situam regimes de supervisão e alternativas. Seus métodos e
resultados não foram reproduzidos no piloto. Ausência de rótulos no destino
não equivale à ausência de supervisão externa durante o pré-treinamento.

Os dois casos de aplicações anteriores são pesquisas publicadas. Não alegamos implantação
comercial nem resultados adicionais no experimento local. O exemplo de 2022
complementa a revisão recente por tratar diretamente da transferência entre
cidades para tráfego celular.
