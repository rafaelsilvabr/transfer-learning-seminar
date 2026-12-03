# Laboratório didático no notebook

A atividade principal está em [`transfer_learning_demo.ipynb`](../notebooks/transfer_learning_demo.ipynb).
Ela funciona dentro do Google Colab/Jupyter, com controles Python nas células.
No VS Code/Jupyter local, o modo automático usa saídas diretas e parâmetros
editáveis nas células; consulte o [guia para VS Code](vscode.md).
O arquivo traz resultados reais e código leve incorporados; fotografias e pesos
não são redistribuídos. A exploração não inicia treinamento.

## Preparação antes da aula

Abra pelo [Colab](https://colab.research.google.com/github/rafaelsilvabr/transfer-learning-seminar/blob/main/notebooks/transfer_learning_demo.ipynb)
ou envie apenas o arquivo `.ipynb`. Selecione **Executar tudo** em um runtime CPU.
A primeira célula instala somente bibliotecas de visualização ausentes.
`BAIXAR_FOTOS = True` baixa cerca de 69 MB da fonte oficial e verifica SHA-256.
Confirme que a imagem aparece e que os controles respondem antes da aula.

Se o download falhar, as predições continuam disponíveis e a foto ausente recebe
um aviso. Execute novamente a preparação com internet. Não substitua a foto
por uma ilustração como se ela tivesse sido avaliada pelo modelo.

## Percurso em sala

| Etapa | Ação | Pergunta para a turma |
|---|---|---|
| Hipótese | Escolher A/B/C antes dos resultados | Qual pode adaptar-se mais rápido com poucos rótulos? |
| Quem aprende? | Alternar A/B/C | Quais pesos ficam fixos? O forward continua? |
| Uma imagem | Comparar escores, mover limiar, revelar a classe | A decisão mudou sem treinar? |
| Conjunto | Ler tabela, matrizes e curvas | Uma imagem representa as 128 do teste? |
| Custo | Alternar etapa isolada e acumulado | Por que C inclui o tempo de B? |

Os slides 31–32 reservam 2min30 para hipótese, pesos e uma imagem. Os controles
de resultados e custo acompanham os slides 33–35, integrando a atividade aos
45 minutos. O download e o treinamento opcional ficam fora desse tempo. Para
uma aula prática separada, explore o percurso completo com mais tempo.

O primeiro exemplo destaca uma discordância entre B/C quando ela existe.
É uma seleção didática; as tabelas usam o conjunto inteiro. O seletor oferece
as 128 imagens. O limiar altera somente a regra, mantendo os escores fixos.
As métricas oficiais continuam em 0,50. Um limiar para uso real deve ser escolhido
na validação, sem otimização pelo teste. A sigmoid não garante calibração.

## Treinamento opcional

Mantenha `EXECUTAR_TREINO = False` para a apresentação. Se ativado, a célula
cria um ambiente isolado, instala `requirements.txt` e chama o mesmo `src.train`.
`PERFIL` escolhe `smoke`, `classroom`, `pilot` ou `experiment`. Use `classroom` para o protocolo revisado. Cada execução recebe um
diretório novo e uma identificação separada dos números arquivados. A célula
seguinte permite baixar um ZIP de resultados sem fotos ou checkpoints.
O pipeline de treino foi executado localmente na revisão. O botão de treino opcional no serviço Colab não foi usado nesta sessão.

## Situação real do experimento

| Condição | Acertos | Acurácia | Tempo acumulado |
|---|---:|---:|---:|
| A, do zero | 64/128 | 50,0% | 389,0 s |
| B, extração | 118/128 | 92,2% | 16,7 s |
| C, ajuste fino | 121/128 | 94,5% | 30,1 s |

A executou 28 épocas e selecionou o checkpoint da época 6; B/C executaram
3/2. A usa BN treinável com momentum 0,9; B/C preservam a BN da origem.
O diagnóstico registrado no relatório compara a saída constante do piloto com
as 128 saídas distintas de A revisado. A continua com 50% de acurácia: corrigir a saída
constante não garante generalização. O teste foi reutilizado e os orçamentos
diferem. C acrescentou 13,3 s após B.
Veja o [relatório completo](../results/REPORT.md).

## Atualização

```bash
python -m tools.validate_results
python -m tools.build_colab_notebook
python -m pytest -q
python -m tools.package_project
```

O gerador incorpora os fontes, os dados leves atuais e os registros de A do piloto preservado. O carregador confere
marcador de conclusão, hash do resumo, ordem das imagens, probabilidades,
acurácias, checkpoint pai e custo acumulado. Revise a narrativa antes de trocar
a revisão 256/64/128 e 28/3/2 por outro perfil. Não salve outputs com fotos no
notebook público. A versão distribuída tem todas as saídas vazias.
