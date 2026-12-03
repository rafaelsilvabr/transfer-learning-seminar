# Usar o notebook no VS Code

[Início](../README.md) · [Notebook](../notebooks/transfer_learning_demo.ipynb)

1. Abra `notebooks/transfer_learning_demo.ipynb` no editor de notebooks.
2. No canto superior direito, selecione um kernel Python com `ipykernel` instalado. Se você já usa o ambiente do projeto, escolha `.venv`.
3. Clique em **Run All / Executar Tudo**. Apenas abrir o arquivo ou executar a preparação não produz todas as visualizações.
4. Aguarde a preparação das fotos e percorra as células. O treinamento fica desativado por padrão.

A primeira célula instala bibliotecas Python de visualização que estiverem
ausentes. Para preparar manualmente o ambiente local, execute na raiz do projeto:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-notebook.txt
```

## Fotos e gráficos sem widgets

No modo `"automatico"`, o notebook apresenta saídas diretas no VS Code/Jupyter
local. Fotos são emitidas como JPEG e gráficos como PNG; os diagramas e tabelas
usam HTML simples. A exibição não precisa baixar scripts de widgets de uma CDN.
O mesmo modo automático mantém os controles interativos no Google Colab.

Para explorar no VS Code, altere os parâmetros de uma célula e execute-a outra vez
com **Shift+Enter**:

| Parâmetro | O que explorar |
|---|---|
| `HIPOTESE` | Registrar `"A"`, `"B"` ou `"C"` antes de observar os resultados. |
| `ESTRATEGIA` | Trocar o diagrama dos pesos entre A/B/C. |
| `IMAGEM` | Escolher de 1 a 128; `None` usa o exemplo inicial. |
| `LIMIAR` | Alterar a regra de decisão sem mudar os pesos ou os escores. |
| `REVELAR_CLASSE` | Mostrar a classe real e os acertos/erros. |
| `CURVA` | Alternar `"loss"` e `"accuracy"`. |
| `CUSTO_ACUMULADO` | Incluir ou separar o custo da etapa B antes de C. |

Os parâmetros da célula são usados no modo direto. No modo interativo, use os
controles que aparecem abaixo dela.

## Se algo não aparecer

**Mensagem `Could not render content for 'application/vnd.jupyter.widget-view+json'`:**
atualize para a versão atual do notebook e mantenha
`MODO_EXIBICAO = "automatico"` ou escolha `"estatico"` na preparação. Execute
novamente todas as células. O [suporte de widgets no VS Code](https://github.com/microsoft/vscode-jupyter/wiki/IPyWidget-Support-in-VS-Code-Python)
pode depender de scripts externos; o modo direto evita essa dependência.

**A foto está indisponível, mas o gráfico aparece:** mantenha
`BAIXAR_FOTOS = True`, execute a preparação com internet e execute novamente a
célula da imagem. O notebook reaproveita dados locais quando disponíveis e
verifica o hash da foto antes de mostrá-la. Fotos não vêm incorporadas ao `.ipynb`.

**Todas as células continuam com `[ ]`:** confira o kernel selecionado e use
**Run All**. Se a sessão ficar pendente, salve o arquivo e use
**Developer: Reload Window**, depois selecione o kernel e execute novamente.
Veja também a [documentação de notebooks do VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks).

Se seu ambiente já renderiza widgets, você pode definir
`MODO_EXIBICAO = "interativo"` e executar tudo para usar seletores e sliders.
