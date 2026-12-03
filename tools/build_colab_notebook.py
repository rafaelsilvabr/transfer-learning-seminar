"""Gerar um .ipynb autocontido para Colab/Jupyter, com código e dados leves incorporados."""
from __future__ import annotations

import base64
import hashlib
import io
import json
from pathlib import Path
import textwrap
import zipfile

ROOT=Path(__file__).resolve().parents[1]


def embedded_bundle():
    files=list((ROOT/"src").glob("*.py"))
    files += [ROOT/"configs"/name for name in ("smoke.yaml","pilot.yaml","experiment.yaml","classroom.yaml")]
    files += list((ROOT/"results/metrics").glob("*"))
    files += [ROOT/"results/archive/pilot_20261020/metrics"/name for name in
              ("A_predictions.csv","A_history.csv","summary.json","COMPLETE.json")]
    files += [ROOT/name for name in ("requirements.txt","LICENSE","THIRD_PARTY.md",
                                   "tools/build_classroom_demo.py","tools/notebook_classroom.py")]
    out=io.BytesIO()
    with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(files):
            if not path.is_file() or path.suffix not in {".py",".yaml",".txt",".md",".json",".csv",""}:
                continue
            info=zipfile.ZipInfo(path.relative_to(ROOT).as_posix(),date_time=(2026,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            archive.writestr(info,path.read_bytes())
    return out.getvalue()


def build():
    bundle=embedded_bundle();digest=hashlib.sha256(bundle).hexdigest()
    rows=json.loads((ROOT/'results/metrics/summary.json').read_text(encoding='utf-8'))
    encoded=base64.b64encode(bundle).decode("ascii")
    cells=[]
    def cell(kind,source,title=None):
        value={"cell_type":kind,"id":f"tl-{len(cells):02d}","metadata":{},
               "source":textwrap.dedent(source).strip().splitlines(keepends=True)}
        if kind=="code":value.update(execution_count=None,outputs=[])
        if title:value["metadata"]={"cellView":"form","jupyter":{"source_hidden":True}}
        cells.append(value)
    cell("markdown",'''\
    # Transfer Learning: um laboratório em cinco passos

    **Para executar no Google Colab:** envie apenas este arquivo `.ipynb` e selecione **Ambiente de execução → Executar tudo**. A exploração usa CPU e não inicia treinamento. Os controles aparecem dentro do notebook.

    **Para executar no VS Code:** selecione seu kernel Python no canto superior direito e clique em **Run All / Executar Tudo**. No modo automático, fotos, diagramas e gráficos aparecem como saídas diretas, sem depender do renderizador de widgets. Para explorar outra imagem ou limiar, altere os parâmetros da respectiva célula e execute-a novamente com **Shift+Enter**.

    O notebook é autocontido: traz os resultados reais, os históricos e os módulos de código necessários. Não exige copiar a pasta do projeto nem abrir uma página externa. Na primeira execução, verifica as bibliotecas de visualização e pode baixar as fotos da fonte oficial do TensorFlow (cerca de 69 MB). As fotos e os pesos não estão incorporados ao notebook.

    **Percurso de aprendizado:** formule uma hipótese, veja quais pesos aprendem, compare a mesma foto em A/B/C, examine os resultados do conjunto e entenda o custo acumulado. Ao final, você deverá conseguir explicar a diferença entre treinamento do zero, extração de características e ajuste fino.

    Para começar pelos conceitos, consulte o [guia de aprendizado](https://github.com/rafaelsilvabr/transfer-learning-seminar/blob/main/docs/learning-guide.md). A exploração usa uma execução com 256/64/128 imagens de treino/validação/teste e uma semente; suas conclusões são exploratórias.

    Ao final há uma etapa opcional para repetir o treinamento, separada da exploração. `MODO_EXIBICAO = "automatico"` usa controles no Colab e saídas diretas no VS Code/Jupyter local. Você também pode escolher `"interativo"` em um ambiente com widgets funcionando, ou `"estatico"` em qualquer ambiente.
    ''')
    bootstrap='''\
    #@title Preparar o laboratório (executar uma vez)
    BAIXAR_FOTOS = True #@param {type:"boolean"}
    MODO_EXIBICAO = "automatico" #@param ["automatico", "interativo", "estatico"]

    import base64, hashlib, importlib.util, io, os, subprocess, sys, zipfile
    from pathlib import Path

    requirements = {"ipywidgets":"ipywidgets>=8.1,<9", "matplotlib":"matplotlib>=3.7,<4", "PIL":"Pillow>=10,<13"}
    missing = [requirement for module, requirement in requirements.items() if importlib.util.find_spec(module) is None]
    if missing:
        subprocess.run([sys.executable,"-m","pip","install","-q",*missing],check=True)
    try:
        from google.colab import output
        output.enable_custom_widget_manager()
        IN_COLAB = True
    except ImportError:
        IN_COLAB = False
    assert MODO_EXIBICAO in {"automatico", "interativo", "estatico"}
    INTERATIVO = IN_COLAB if MODO_EXIBICAO == "automatico" else MODO_EXIBICAO == "interativo"
    from IPython.display import display, HTML

    BUNDLE_SHA256 = "__DIGEST__"
    BUNDLE_BASE64 = "__ENCODED__"
    bundle = base64.b64decode(BUNDLE_BASE64)
    assert hashlib.sha256(bundle).hexdigest() == BUNDLE_SHA256, "Pacote incorporado inválido"
    base = Path("/content") if IN_COLAB else Path.cwd()
    LAB_ROOT = base / (".transfer_learning_lab_" + BUNDLE_SHA256[:10])
    LAB_ROOT.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(bundle)) as archive:
        assert all((LAB_ROOT/name).resolve().is_relative_to(LAB_ROOT.resolve()) for name in archive.namelist())
        archive.extractall(LAB_ROOT)
    if str(LAB_ROOT) not in sys.path:
        sys.path.insert(0,str(LAB_ROOT))
    # Iniciar nova configuração ao executar outra versão na mesma sessão.
    for name in list(sys.modules):
        if name=="tools" or name.startswith("tools."):
            del sys.modules[name]
    from tools.build_classroom_demo import load_payload
    from tools.notebook_classroom import ClassroomLab, download_photos
    REGISTRADO = load_payload(LAB_ROOT/"results/metrics")
    lab = ClassroomLab(LAB_ROOT,REGISTRADO)
    if BAIXAR_FOTOS:
        print("Preparando as fotografias do teste; o arquivo é conferido por SHA-256...")
        try:
            # Reaproveitar dados locais quando uma nova versão muda o pacote incorporado.
            candidates = [base, base.parent, *base.glob(".transfer_learning_lab_*")] if not IN_COLAB else []
            cached = next((candidate/"data/cats_and_dogs_filtered" for candidate in candidates
                           if all((candidate/"data/cats_and_dogs_filtered"/s["path"]).is_file()
                                  for s in REGISTRADO["samples"])), None)
            lab.photo_root = cached or download_photos(LAB_ROOT,[s["path"] for s in REGISTRADO["samples"]])
            print("Fotografias prontas.")
        except Exception as exc:
            print("Não foi possível obter as fotos nesta tentativa:",str(exc))
            print("Você pode continuar com as predições reais ou executar esta célula novamente.")
    print("Pronto: resultados registrados carregados. Nenhum treinamento foi iniciado.")
    print("Execução original:",REGISTRADO["completed_utc"])
    print("Exibição:", "controles interativos" if INTERATIVO else "fotos e gráficos diretos; edite os parâmetros das células e execute-as novamente")
    '''
    bootstrap=textwrap.dedent(bootstrap).replace("__DIGEST__",digest).replace("__ENCODED__",encoded)
    cell("code",bootstrap,title="setup")
    cell("markdown",'''\
    ## 1. Formule uma hipótese

    Temos poucos exemplos rotulados. Qual estratégia você espera que se adapte mais rapidamente?

    - **A:** começa com pesos aleatórios.
    - **B:** reutiliza a base do ImageNet e aprende uma nova cabeça.
    - **C:** continua B e adapta também parte da base.

    Escolha antes de consultar os resultados. Depois vamos discutir o que sustentou ou contrariou a hipótese.
    ''')
    cell("code",'''\
    HIPOTESE = None  # No modo direto: None, "A", "B" ou "C".
    if INTERATIVO:
        display(lab.hypothesis_view())
    else:
        lab.hypothesis_static(HIPOTESE)
    ''')
    cell("markdown",'''\
    ## 2. Quem aprende?

    Alterne A/B/C nos controles ou mude `ESTRATEGIA` na célula abaixo. As cores e os rótulos indicam pesos fixos e ajustáveis. Os grupos do desenho são esquemáticos.

    **Pergunta:** congelar impede a passagem da imagem? Não. A base continua calculando características. Em B/C, todas as Batch Normalization permanecem fixas, inclusive dentro dos blocos superiores liberados em C.
    ''')
    cell("code",'''\
    ESTRATEGIA = "B"  # "A", "B" ou "C"; execute novamente para atualizar o diagrama.
    if INTERATIVO:
        display(lab.learning_view())
    else:
        lab.learning_static(ESTRATEGIA)
    ''')
    cell("markdown",'''\
    ## 3. A mesma foto, três decisões

    Escolha uma das 128 imagens do teste. Compare a saída para cão e, depois, marque **Revelar classe real** ou defina `REVELAR_CLASSE = True`. O primeiro exemplo destaca uma discordância entre B e C, quando existe, para discussão; ele não representa sozinho o teste inteiro.

    Mova o limiar e veja a decisão mudar sem alterar os pesos. A saída sigmoid não é garantia de calibração. O controle serve para entender a regra; escolher um limiar para uso real exige validação separada. As métricas oficiais abaixo usam sempre **0,50**.

    No modo direto, altere `IMAGEM` e `LIMIAR` e execute novamente a célula abaixo. `IMAGEM = None` seleciona o exemplo inicial; um número entre 1 e 128 seleciona outra foto.
    ''')
    cell("code",'''\
    IMAGEM = None  # None para o exemplo inicial, ou um número de 1 a 128.
    LIMIAR = 0.50
    REVELAR_CLASSE = False
    if INTERATIVO:
        display(lab.sample_view())
    else:
        lab.sample_static(None if IMAGEM is None else IMAGEM - 1, LIMIAR, REVELAR_CLASSE)
    ''')
    cell("markdown",'''\
    ## 4. Compare o conjunto, além de uma imagem

    A tabela e as matrizes usam todo o teste comum, com limiar 0,50. As linhas das matrizes são classes reais e as colunas são classes previstas.

    **Questões:** A acertou ambas as classes? Quantos acertos líquidos separam B e C? Esses números permitem generalizar para outros orçamentos e sementes?
    ''')
    cell("code","lab.results_view()")
    cell("markdown",'''\
    ### O caminho de aprendizagem

    Troque entre perda e acurácia nos controles ou em `CURVA`. Cada coluna mostra as épocas daquela etapa. As curvas de treino incluem augmentation e dropout; a validação usa inferência. A tabela consolidada de treino limpo tem outra condição de avaliação.
    ''')
    cell("code",'''\
    CURVA = "loss"  # "loss" para perda ou "accuracy" para acurácia.
    if INTERATIVO:
        display(lab.history_view())
    else:
        lab.history_static(CURVA)
    ''')
    cell("markdown",'''\
    ## 5. Quanto custa chegar a C?

    Alterne **Custo acumulado** e **Etapa isolada** nos controles ou em `CUSTO_ACUMULADO`. C herda o treinamento de B, portanto o custo para obter C soma B e seu ajuste adicional. Esses tempos foram medidos na CPU desta execução e não preveem a duração no Colab.

    O cronômetro cobre `model.fit`, com validação e checkpoints. Download, avaliação final e pré-treinamento externo ficam fora desses tempos.
    ''')
    cell("code",'''\
    CUSTO_ACUMULADO = True  # False para mostrar apenas a duração de cada etapa.
    if INTERATIVO:
        display(lab.cost_view())
    else:
        lab.cost_static(CUSTO_ACUMULADO)
    ''')
    cell("markdown",'''\
    ## Discussão e conexão matemática

    Escreva sua conclusão em duas frases: uma observação da execução e uma limitação.

    Com $f(x;\\theta,\\phi)=\\sigma(w^\\top h(x;\\theta)+b)$, os parâmetros $\\theta$ pertencem à base e $\\phi=(w,b)$ à cabeça.

    - Em B, minimizamos a perda em $\\phi$, com $\\theta=\\theta_S$ fixo.
    - Em C, liberamos parte de $\\theta$ e continuamos a partir do checkpoint de B.

    Congelar impõe atualização zero nos pesos fixos; não exige gradiente matemático zero. As estratégias usam orçamentos diferentes; B/C também herdam supervisão externa. Uma semente e um teste pequeno, já inspecionado durante o desenvolvimento, não estabelecem superioridade geral. Consulte o [protocolo e as limitações](https://github.com/rafaelsilvabr/transfer-learning-seminar/blob/main/docs/methodology.md) e o [relatório experimental](https://github.com/rafaelsilvabr/transfer-learning-seminar/blob/main/results/REPORT.md) para interpretar os resultados.

    **Referências:** [Pan e Yang (2010)](https://doi.org/10.1109/TKDE.2009.191), [Sandler et al. (2018)](https://doi.org/10.1109/CVPR.2018.00474), [Plested et al. (2026)](https://doi.org/10.1007/s10462-026-11491-z) e [guia Keras](https://keras.io/guides/transfer_learning/).
    ''')
    cell("markdown",'''\
    ## Opcional: executar um novo treinamento

    Mantenha **EXECUTAR_TREINO = False** para explorar os resultados disponíveis. Ativar essa opção instala as dependências de treinamento em um ambiente separado e executa o código incorporado do projeto. A primeira instalação e os pesos do ImageNet precisam de internet e podem levar vários minutos.

    - `smoke`: 32/16/16 imagens e uma época por etapa, para verificar o pipeline.
    - `classroom`: configuração dos resultados disponíveis, com até 60/3/2 épocas em A/B/C.
    - `pilot`: configuração exploratória original, com orçamento curto de 3/3/2 épocas.
    - `experiment`: até 1200/300/450 imagens e 10/10/5 épocas, para explorar um subconjunto maior.

    O treinamento usa os mesmos módulos `src/`, cria um diretório novo e mantém as decisões de checkpoint na validação. Seus resultados aparecerão identificados como **nova execução**, separados dos resultados registrados acima. GPU é opcional e depende da compatibilidade/disponibilidade do runtime.
    ''')
    cell("code",'''\
    #@title Executar novamente (opcional)
    EXECUTAR_TREINO = False #@param {type:"boolean"}
    PERFIL = "classroom" #@param ["smoke", "classroom", "pilot", "experiment"]

    if EXECUTAR_TREINO:
        import json, venv
        from datetime import datetime, timezone
        assert PERFIL in {"smoke","classroom","pilot","experiment"}
        env = LAB_ROOT/"training_env"
        python_train = env/("Scripts/python.exe" if os.name=="nt" else "bin/python")
        if not python_train.exists():
            venv.EnvBuilder(with_pip=True).create(env)
        subprocess.run([str(python_train),"-m","pip","install","-q","-r",str(LAB_ROOT/"requirements.txt")],check=True)
        run_id=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        RUN=LAB_ROOT/"results/runs"/f"{PERFIL}_{run_id}"
        # Gerar o YAML no ambiente de treinamento evita trocar as bibliotecas do kernel.
        configure = "import pathlib,yaml; p=pathlib.Path(__import__('sys').argv[1]); c=yaml.safe_load(p.read_text()); c['output']=__import__('sys').argv[3]; pathlib.Path(__import__('sys').argv[2]).write_text(yaml.safe_dump(c))"
        config_file=LAB_ROOT/f"config_{run_id}.yaml"
        subprocess.run([str(python_train),"-c",configure,str(LAB_ROOT/f"configs/{PERFIL}.yaml"),str(config_file),str(RUN)],check=True)
        subprocess.run([str(python_train),"-m","src.train","--config",str(config_file)],cwd=LAB_ROOT,check=True)
        assert (RUN/"COMPLETE.json").is_file()
        NOVA_EXECUCAO=load_payload(RUN/"metrics")
        display(HTML("<h3>Nova execução concluída</h3>"))
        display(lab.result_table(NOVA_EXECUCAO))
        print("Resultados novos:",RUN)
    else:
        print("Nenhum treinamento foi iniciado. Os controles usam os resultados registrados.")
    ''',title="training")
    cell("markdown",'''\
    ### Guardar os resultados novos

    Esta célula exporta uma nova execução somente se você tiver ativado o treinamento. Fotografias, ambiente e checkpoints ficam fora do ZIP. No Colab, baixe o arquivo antes de encerrar o runtime, cujo armazenamento é temporário.
    ''')
    cell("code",'''\
    if EXECUTAR_TREINO:
        export=LAB_ROOT/f"resultados_{run_id}.zip"
        with zipfile.ZipFile(export,"w",zipfile.ZIP_DEFLATED) as archive:
            for item in RUN.rglob("*"):
                if item.is_file() and "checkpoints" not in item.parts:
                    archive.write(item,item.relative_to(RUN))
        if IN_COLAB:
            from google.colab import files
            files.download(str(export))
        else:
            print("Arquivo:",export)
    else:
        print("Exploração concluída. Não houve nova execução para exportar.")
    ''')
    cell("markdown",'''\
    ## Identificação e atribuições

    A primeira célula identifica a execução que gerou os resultados disponíveis. As métricas e probabilidades conservam o vínculo com os checkpoints, o manifesto e o hash do resumo. O notebook não contém pesos treinados nem fotografias. Os registros completos estão no [relatório experimental](https://github.com/rafaelsilvabr/transfer-learning-seminar/blob/main/results/REPORT.md).

    As fotos são da versão filtrada Cats vs. Dogs distribuída no [tutorial TensorFlow](https://www.tensorflow.org/tutorials/images/transfer_learning). Os direitos dos dados e pesos pertencem às respectivas fontes; código autoral sob MIT. As atribuições completas estão no arquivo `THIRD_PARTY.md` extraído junto ao código do laboratório.

    Bibliotecas de interação: [ipywidgets](https://ipywidgets.readthedocs.io/en/stable/) e suporte de widgets do Google Colab.
    ''')
    notebook={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},
              "language_info":{"name":"python"},"colab":{"name":"transfer_learning_demo.ipynb","toc_visible":True},
              "transfer_learning":{"embedded_bundle_sha256":digest,"standalone":True,"default_training":False}},
              "nbformat":4,"nbformat_minor":5}
    target=ROOT/"notebooks/transfer_learning_demo.ipynb"
    target.write_text(json.dumps(notebook,ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
    print(json.dumps({"path":str(target),"cells":len(cells),"bytes":target.stat().st_size,"bundle_sha256":digest}))
    return target


if __name__=="__main__":
    build()
