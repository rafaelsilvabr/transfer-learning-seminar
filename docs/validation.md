# Validação da implementação

Ambiente real registrado em [`../results/metrics/environment.json`](../results/metrics/environment.json).
O piloto foi executado com TensorFlow 2.20.0, Keras 3.11.3, Python 3.12 e CPU.
Não executamos o perfil principal, múltiplas sementes ou treinamento em GPU.

## Testes automatizados

Seis testes passaram. Eles verificam separação reprodutível dos splits,
estabilidade do teste ao alterar o limite do treino, rejeição de duplicatas,
convenção das métricas, deduplicação por pixels e a política de treinamento.
O teste de modelos verifica que B preserva a base, que o descongelamento não
reinicializa pesos e que C pode atualizar convoluções superiores sem mudar BN.
As fixtures desse teste usam pesos aleatórios para evitar dependência de rede.
Elas **não são dados usados para produzir as métricas da apresentação**.

Após ajustar o arredondamento das frações para obter exatamente 70/15/15 em
3.000 imagens, os cinco testes do protocolo foram executados novamente e passaram.
O teste de modelos não depende dessa divisão. `pip check` também passou.

## Execução com fotografias reais

O piloto completo executou A, B e C, carregou os checkpoints e gerou os sete
gráficos solicitados. O marcador [`COMPLETE.json`](../results/metrics/COMPLETE.json)
identifica a execução concluída. Metadados e históricos permitem distinguir
treinamento de inferência limpa e tempo adicional de tempo acumulado.

As métricas foram recalculadas a partir dos arquivos de predições. A auditoria
verifica as matrizes de confusão, igualdade de exemplos/ordem do teste, hashes
dos fontes usados, ausência de duplicatas exatas e a soma do custo B+C.
Resultado em [`audit.json`](../results/metrics/audit.json).

```bash
python -m pytest -q
python -m tools.validate_results
```

O checkpoint de pesos também contém registros do otimizador. Na avaliação, Keras
pode avisar que os slots do Adam não foram carregados no novo otimizador. Essa
avaliação não executa atualizações e usa os pesos do modelo. C, por definição,
recompila com um novo otimizador antes do treinamento adicional.

## Notebook e portabilidade

Na versão inicial, as cinco células Python do notebook passaram na compilação
de sintaxe. A lógica de treino chamada por ele foi executada localmente pelo mesmo módulo `src.train`.
Não foi realizada uma execução integral dentro do serviço Google Colab nesta
sessão. Disponibilidade de GPU e diferenças numéricas entre ambientes continuam
sendo limitações, detalhadas na metodologia.

## Demonstração didática, revisão em 26/11/2026

O piloto arquivado passou novamente pela auditoria de predições, hashes e
custos. Os seis testes anteriores passaram novamente. Seis testes adicionais
da demonstração passaram, verificando alinhamento das imagens, dados reais,
probabilidades, caminhos locais, resumo desatualizado e custo acumulado.

O notebook foi reorganizado em 18 células, com exploração como padrão. Todas
as células Python foram compiladas e executadas sequencialmente nesse modo
em Python local, sem instalar dependências, baixar dados ou iniciar treino.
Essa verificação não equivale a uma execução dentro do serviço Colab ou de um
kernel Jupyter. O modo de treino continua chamando o mesmo `src.train` validado
no piloto; não foi repetido nesta revisão.

As interações da demonstração foram verificadas em um ambiente JavaScript com
DOM mínimo: navegação nas cinco etapas, hipótese, seleção A/B/C, 128 exemplos,
classe real, limiar, imagem ausente, métricas e custo acumulado. A conferência
visual no navegador não foi concluída: a ferramenta de automação retornou uma
continuação expirada. Portanto, não afirmamos revisão visual ou teste no Colab.
O teste de conexão HTTP local também não foi concluído neste ambiente restrito;
a demonstração foi construída para abrir diretamente como arquivo, sem servidor.
As 128 fotografias de teste foram encontradas na pasta local e não foram
incorporadas ao pacote público.

Nenhum fonte de `src/` ou resultado do treinamento foi alterado para construir
a experiência didática. Os números continuam sendo os do piloto identificado.

## Notebook interativo, revisão em 02/12/2026

O notebook atual tem 20 células, nove executáveis. Foi validado com nbformat e
executado integralmente em um kernel Jupyter novo, a partir de diretório isolado,
com as bibliotecas ipywidgets/Matplotlib e sem depender de uma cópia externa do
projeto. O teste desativou apenas o download das fotos; as nove células passaram
e nenhum treinamento foi iniciado. O ZIP incorporado conserva os fontes e os
resultados arquivados. A distribuição tem outputs vazios.

Os 15 testes passaram: seis de protocolo/modelo, seis de integridade da
demonstração e três sobre os controles Python. Eles verificam mudanças no
limiar sem alterar escores, revelação da classe, troca de amostra, seleção de
estratégia e empilhamento do custo B+C. As fotos locais são conferidas pelos
hashes do manifesto antes de aparecerem nos controles.

A execução no serviço Google Colab não foi realizada nesta sessão. O notebook
ativa o gerenciador oficial de widgets quando detecta Colab. O treinamento
opcional chama os mesmos módulos do piloto e não foi repetido nesta revisão.

## Revisão de BN e orçamento de A

Nova execução completa `classroom_bn_v1`: A encerrou por validação após 28
épocas; checkpoint selecionado da época 6. B/C executaram 3/2 épocas.
O piloto original foi arquivado com fontes exatos, e tanto a auditoria antiga
quanto a nova passaram. Os checkpoints reais de A/B/C foram recarregados;
suas predições reproduzem os CSV com tolerância absoluta 1e-7. A tem 128
valores distintos no teste, permanecendo com 50% de acurácia.

Os 16 testes passaram, incluindo configuração de momentum exclusiva de A,
atualização real de suas estatísticas e preservação das estatísticas em B/C.
O notebook tem agora 22 células, dez executáveis; o modo de exploração foi
executado integralmente em kernel Jupyter limpo, sem iniciar novo treino.
O serviço Colab não foi executado nesta sessão. O novo diagnóstico e as curvas
usam dados arquivados; a seleção de checkpoint usou somente validação.

## Organização como material de aprendizado

O README passou a apresentar uma trilha de estudo, com guias de conceitos e
execução. Foram verificados os 37 links locais desses guias, do README e da
fundamentação matemática. O histórico de revisão permanece na documentação
técnica, fora do percurso introdutório do notebook.

O notebook distribuído tem 20 células, nove executáveis, com outputs vazios.
A versão foi validada com nbformat e executada integralmente em um kernel
Jupyter novo, sem download de fotos e sem iniciar treinamento. O serviço Colab
e o treinamento opcional não foram executados nesta alteração. A auditoria dos
resultados atuais passou, incluindo a correspondência dos hashes dos fontes.

## Exibição direta no VS Code

O modo automático mantém widgets no Colab e usa saídas nativas no ambiente
local. Foram executadas as nove células em um kernel novo, com fotografias
reais do teste e backend Matplotlib Agg: uma saída JPEG e quatro PNG foram
emitidas, sem `application/vnd.jupyter.widget-view+json` e sem treinamento.
Isso verifica o conteúdo das saídas, além da simples conclusão das células.

Os 18 testes passaram, incluindo a emissão de PNG sem criar widgets, a exibição
de JPEG e a recusa de uma foto cujo hash difere do manifesto. O modo interativo
continua coberto pelos testes dos callbacks. A execução no serviço Colab não
foi repetida nesta alteração. O notebook público conserva outputs vazios.
