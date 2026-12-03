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

    O notebook é autocontido: traz os resultados reais, os históricos e os módulos de código necessários. Não exige copiar a pasta do projeto nem abrir uma página externa. Na primeira execução, verifica as bibliotecas de visualização e pode baixar as fotos da fonte oficial do TensorFlow (cerca de 69 MB). As fotos e os pesos não estão incorporados ao notebook.

    **Percurso da aula:** hipótese, pesos que aprendem, a mesma foto em A/B/C, diagnóstico das saídas de A, resultados do conjunto e custo acumulado. A execução usa os mesmos subconjuntos de 256/64/128 imagens e uma semente. O orçamento e a política de Batch Normalization de A foram revistos; seus históricos e o checkpoint escolhido estão identificados abaixo. As conclusões continuam exploratórias.

    Ao final há uma etapa opcional para repetir o treinamento, separada da exploração. O arquivo também funciona em Jupyter compatível com `ipywidgets`.
    ''')
    bootstrap='''\
    #@title 1. Preparar a aula (executar uma vez)
    BAIXAR_FOTOS = True #@param {type:"boolean"}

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
            lab.photo_root = download_photos(LAB_ROOT,[s["path"] for s in REGISTRADO["samples"]])
            print("Fotografias prontas.")
        except Exception as exc:
            print("Não foi possível obter as fotos nesta tentativa:",str(exc))
            print("Você pode continuar com as predições reais ou executar esta célula novamente.")
    print("Pronto: resultados registrados carregados. Nenhum treinamento foi iniciado.")
    print("Execução original:",REGISTRADO["completed_utc"])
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
    cell("code","display(lab.hypothesis_view())")
    cell("markdown",'''\
    ## 2. Quem aprende?

    Alterne A/B/C. As cores e os rótulos indicam pesos fixos e ajustáveis. Os grupos do desenho são esquemáticos.

    **Pergunta:** congelar impede a passagem da imagem? Não. A base continua calculando características. Em B/C, todas as Batch Normalization permanecem fixas, inclusive dentro dos blocos superiores liberados em C.
    ''')
    cell("code","display(lab.learning_view())")
    cell("markdown",'''\
    ## 3. A mesma foto, três decisões

    Escolha uma das 128 imagens do teste. Compare a saída para cão e, depois, marque **Revelar classe real**. O primeiro exemplo destaca uma discordância entre B e C, quando existe, para discussão; ele não representa sozinho o teste inteiro.

    Mova o limiar e veja a decisão mudar sem alterar os pesos. A saída sigmoid não é garantia de calibração. O controle serve para entender a regra; escolher um limiar para uso real exige validação separada. As métricas oficiais abaixo usam sempre **0,50**.
    ''')
    cell("code","display(lab.sample_view())")
    cell("markdown",'''\
    ## 4. Compare o conjunto, além de uma imagem

    A tabela e as matrizes usam todo o teste comum, com limiar 0,50. As linhas das matrizes são classes reais e as colunas são classes previstas.

    **Questões:** A acertou ambas as classes? Quantos acertos líquidos separam B e C? Esses números permitem generalizar para outros orçamentos e sementes?
    ''')
    cell("code","lab.results_view()")
    cell("markdown",'''\
    ### O caminho de aprendizagem

    Troque entre perda e acurácia. Cada coluna mostra as épocas daquela etapa. As curvas de treino incluem augmentation e dropout; a validação usa inferência. A tabela consolidada de treino limpo tem outra condição de avaliação.
    ''')
    cell("code","display(lab.history_view())")
    cell("markdown",'''\
    ### Por que A mostrava 0,498 em todas as fotos?

    O piloto original produzia exatamente 0,498310387 nas 128 imagens, com representação quase constante em inferência. O novo protocolo amplia o treino de A e usa `momentum=0.9` em suas Batch Normalization; B/C mantêm a BN pré-treinada fixa. O controle abaixo compara as predições arquivadas e mostra o diagnóstico na validação. A execução permanece em `training=False` na avaliação; não usamos estatísticas do lote do teste para melhorar o resultado.
    ''')
    cell("code","lab.diagnostics_view()")
    cell("markdown",'''\
    ## 5. Quanto custa chegar a C?

    Alterne **Custo acumulado** e **Etapa isolada**. C herda o treinamento de B, portanto o custo para obter C soma B e seu ajuste adicional. Esses tempos foram medidos na CPU desta execução e não preveem a duração no Colab.

    O cronômetro cobre `model.fit`, com validação e checkpoints. Download, avaliação final e pré-treinamento externo ficam fora desses tempos.
    ''')
    cell("code","display(lab.cost_view())")
    cell("markdown",'''\
    ## Discussão e conexão matemática

    Escreva sua conclusão em duas frases: uma observação da execução e uma limitação.

    Com $f(x;\\theta,\\phi)=\\sigma(w^\\top h(x;\\theta)+b)$, os parâmetros $\\theta$ pertencem à base e $\\phi=(w,b)$ à cabeça.

    - Em B, minimizamos a perda em $\\phi$, com $\\theta=\\theta_S$ fixo.
    - Em C, liberamos parte de $\\theta$ e continuamos a partir do checkpoint de B.

    Congelar impõe atualização zero nos pesos fixos; não exige gradiente matemático zero. A tem um orçamento de treino ampliado e BN treinável com momentum 0,9; B/C herdam supervisão externa e BN fixa. Não é uma comparação com o mesmo custo computacional. Uma semente e um teste de 128 imagens já inspecionado não estabelecem superioridade geral.

    **Referências:** [Pan e Yang (2010)](https://doi.org/10.1109/TKDE.2009.191), [Sandler et al. (2018)](https://doi.org/10.1109/CVPR.2018.00474), [Plested et al. (2026)](https://doi.org/10.1007/s10462-026-11491-z) e [guia Keras](https://keras.io/guides/transfer_learning/).
    ''')
    cell("markdown",'''\
    ## Opcional: executar um novo treinamento

    Mantenha **EXECUTAR_TREINO = False** para a apresentação rápida. Ativar essa opção instala as dependências de treinamento em um ambiente separado e executa o código incorporado do projeto. A primeira instalação e os pesos do ImageNet precisam de internet e podem levar vários minutos.

    - `smoke`: 32/16/16 imagens e uma época por etapa, para verificar o pipeline.
    - `classroom`: revisão de A, até 60 épocas, BN 0,9 e diagnóstico da validação; B/C com 3/2 épocas.
    - `pilot`: reproduz o orçamento original de 3/3/2 épocas; A pode apresentar saídas constantes.
    - `experiment`: até 1200/300/450 imagens e 10/10/5 épocas, ainda sem resultados entregues.

    O treinamento usa os mesmos módulos `src/`, cria um diretório novo e mantém as decisões de checkpoint na validação. Seus resultados aparecerão identificados como **nova execução**; não substituem silenciosamente o piloto acima. GPU é opcional e depende da compatibilidade/disponibilidade do runtime.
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
        print("Nenhum treinamento foi iniciado. Os controles usam o piloto registrado.")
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

    A primeira célula informa a identificação da execução atual. O piloto original de 20/10/2026 permanece arquivado para comparação. As métricas e probabilidades conservam o vínculo com os checkpoints, o manifesto e o hash do resumo. O notebook não contém pesos treinados nem fotografias.

    As fotos são da versão filtrada Cats vs. Dogs distribuída no [tutorial TensorFlow](https://www.tensorflow.org/tutorials/images/transfer_learning). Os direitos dos dados e pesos pertencem às respectivas fontes; código autoral sob MIT. As atribuições completas estão no arquivo `THIRD_PARTY.md` extraído junto ao código da aula.

    Bibliotecas de interação: [ipywidgets](https://ipywidgets.readthedocs.io/en/stable/) e suporte de widgets do Google Colab. Não é necessário usar a demonstração HTML do projeto.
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
