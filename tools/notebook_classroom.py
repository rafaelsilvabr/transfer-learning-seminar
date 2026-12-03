"""Controles Python/Jupyter para a demonstração; não implementa outro treinamento."""
from __future__ import annotations

import ast
import csv
import hashlib
import html
import io
import json
from pathlib import Path
import urllib.request
import zipfile

import ipywidgets as W
import matplotlib.pyplot as plt
from IPython.display import HTML, Image, display

INK, TEAL, ORANGE = "#16313f", "#087e8b", "#b96327"
NAMES = {"A": "Do zero", "B": "Extração", "C": "Ajuste fino"}


def number(value, decimals=1):
    return f"{value:,.{decimals}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def display_figure(fig):
    """Emit a native PNG even when the kernel uses a non-inline backend."""
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=120, bbox_inches="tight")
    display(Image(data=buffer.getvalue()))


def download_photos(root, required_paths=()):
    """Usa URL/hash do pipeline original, sem precisar importar TensorFlow."""
    root = Path(root)
    target = root / "data/cats_and_dogs_filtered"
    required = [target / path for path in required_paths]
    if required and all(path.is_file() for path in required):
        return target
    source = ast.parse((root / "src/dataset.py").read_text(encoding="utf-8"))
    constants = {}
    for node in source.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            if node.targets[0].id in {"DATA_URL", "DATA_SHA256"}:
                constants[node.targets[0].id] = ast.literal_eval(node.value)
    archive = root / "data/downloads/cats_and_dogs_filtered.zip"
    archive.parent.mkdir(parents=True, exist_ok=True)
    if not archive.exists() or hashlib.sha256(archive.read_bytes()).hexdigest() != constants["DATA_SHA256"]:
        part = archive.with_suffix(".download")
        with urllib.request.urlopen(constants["DATA_URL"], timeout=60) as response, part.open("wb") as out:
            while chunk := response.read(1024 * 1024):
                out.write(chunk)
        if hashlib.sha256(part.read_bytes()).hexdigest() != constants["DATA_SHA256"]:
            part.unlink()
            raise ValueError("O arquivo recebido não corresponde ao dataset verificado")
        part.replace(archive)
    destination = (root / "data").resolve()
    with zipfile.ZipFile(archive) as stream:
        if any(not (destination / n).resolve().is_relative_to(destination) for n in stream.namelist()):
            raise ValueError("Caminho inválido no arquivo de dados")
        stream.extractall(destination)
    if required and not all(path.is_file() for path in required):
        raise ValueError("O dataset não contém todas as fotos do teste registrado")
    return target


class ClassroomLab:
    def __init__(self, root, payload, photo_root=None):
        self.root = Path(root)
        self.payload = payload
        self.rows = {r["experiment"]: r for r in payload["rows"]}
        self.samples = payload["samples"]
        self.photo_root = Path(photo_root) if photo_root else self.root / "data/cats_and_dogs_filtered"
        with (self.root / "results/metrics/split_manifest.csv").open(encoding="utf-8", newline="") as stream:
            self.hashes = {r["path"]: r["sha256"] for r in csv.DictReader(stream)}
        self.hypothesis = None

    def sample_state(self, index, threshold=0.5):
        if not isinstance(index, int) or not 0 <= index < len(self.samples):
            raise ValueError(f"Escolha uma imagem de 1 a {len(self.samples)} na célula do notebook")
        if not 0 <= threshold <= 1:
            raise ValueError("Limiar deve estar entre zero e um")
        sample = self.samples[index]
        return {"path": sample["path"], "label": sample["label"],
                "probabilities": sample["p"],
                "decisions": {k: int(v >= threshold) for k, v in sample["p"].items()}}

    def hypothesis_view(self):
        self.hypothesis_control = W.ToggleButtons(
            options=[("A · do zero", "A"), ("B · extração", "B"), ("C · ajuste fino", "C")], value=None)
        self.hypothesis_feedback = W.HTML("Escolha antes de observar os resultados.")
        def update(change):
            self.hypothesis = change["new"]
            self.hypothesis_feedback.value = f"Hipótese registrada: <b>{NAMES[self.hypothesis]}</b>. Vamos examinar o mecanismo."
        self.hypothesis_control.observe(update, names="value")
        return W.VBox([self.hypothesis_control, self.hypothesis_feedback])

    def learning_html(self, method):
        learned = {"A": [True, True, True], "B": [False, False, True], "C": [False, True, True]}[method]
        pieces = []
        for title, active in zip(["Blocos iniciais", "Blocos superiores", "Cabeça"], learned):
            fill = "#f5e4d7" if active else "#dcecf1"
            status = "Pesos ajustáveis" if active else "Pesos fixos"
            pieces.append(f'<div style="flex:1;min-width:160px;background:{fill};padding:22px 12px;text-align:center;color:{INK}"><b>{title}</b><br>{status}</div>')
        r = self.rows[method]
        note = "BN aprende normalmente em A." if method == "A" else "Em B/C, todas as Batch Normalization preservam parâmetros e estatísticas."
        origin = {"A": "Inicialização aleatória.", "B": "Base do ImageNet e nova cabeça.", "C": "Continuação do melhor checkpoint de B, com taxa menor."}[method]
        return ('<div style="display:flex;flex-wrap:wrap;gap:12px">'+''.join(pieces)+
            f'</div><p><b>{number(r["trainable_params"],0)}</b> pesos treináveis de {number(r["total_params"],0)} parâmetros.</p><p>{origin} {note}</p>')

    def hypothesis_static(self, choice=None):
        if choice is not None:
            if choice not in NAMES:
                raise ValueError("Escolha A, B ou C")
            self.hypothesis = choice
        print("A: do zero · B: extração de características · C: ajuste fino")
        print(f"Hipótese: {self.hypothesis}" if self.hypothesis else "Defina HIPOTESE na célula antes de consultar os resultados.")

    def learning_static(self, method="B"):
        display(HTML(self.learning_html(method)))

    def learning_view(self):
        self.method_control = W.ToggleButtons(options=[("A · do zero", "A"), ("B · extração", "B"), ("C · ajuste fino", "C")], value="B")
        self.learning_output = W.HTML()
        def update(change=None):
            self.learning_output.value = self.learning_html(self.method_control.value)
        self.method_control.observe(update, names="value")
        update()
        return W.VBox([self.method_control, self.learning_output])

    def sample_figure(self, index, threshold):
        state = self.sample_state(index, threshold)
        fig, ax = plt.subplots(figsize=(8, 2.8))
        values = [state["probabilities"][k] for k in "ABC"]
        bars = ax.barh([f"{k} · {NAMES[k]}" for k in "ABC"], values, color=["#64748b", TEAL, ORANGE])
        ax.invert_yaxis()
        ax.axvline(threshold, color=INK, linestyle="--", label=f"Limiar {number(threshold,2)}")
        ax.set_xlim(0, 1.15)
        ax.set_xticks([0,.25,.5,.75,1], ["0", "0,25", "0,50", "0,75", "1"])
        ax.set_xlabel("Saída sigmoid para cão (sem garantia de calibração)")
        for bar, value in zip(bars, values):
            ax.text(value+.015, bar.get_y()+bar.get_height()/2, number(value,3), va="center")
        ax.legend(loc="lower right")
        ax.spines[["top","right"]].set_visible(False)
        fig.tight_layout()
        return fig

    def initial_sample_index(self):
        return next((s["id"] for s in self.samples if (s["p"]["B"]>=.5)!=(s["p"]["C"]>=.5)),0)

    def photo_data(self, index):
        path = self.photo_root / self.samples[index]["path"]
        if not path.is_file():
            return None, "Foto indisponível. Execute a preparação com BAIXAR_FOTOS = True e execute esta célula novamente."
        content = path.read_bytes()
        if hashlib.sha256(content).hexdigest() != self.hashes[self.samples[index]["path"]]:
            return None, "A foto não corresponde ao hash da amostra registrada."
        return content, "Foto do teste comum aos três modelos."

    def prediction_html(self, index, threshold, reveal):
        state = self.sample_state(index, threshold)
        lines = []
        for method, decision in state["decisions"].items():
            name = ["gato", "cão"][decision]
            result = ""
            if reveal:
                result = " · acerto" if decision == state["label"] else " · erro"
            lines.append(f"<li><b>{method}</b>: {name}{result}</li>")
        truth = f"Classe real: <b>{['gato','cão'][state['label']]}</b>" if reveal else "Classe real oculta."
        return f"<ul>{''.join(lines)}</ul><p>{truth}</p><small>Referência: {html.escape(state['path'])}</small>"

    def sample_static(self, index=None, threshold=.5, reveal=False):
        index = self.initial_sample_index() if index is None else index
        self.sample_state(index, threshold)
        content, note = self.photo_data(index)
        print(f"Imagem {index+1} de {len(self.samples)}. {note}")
        if content:
            display(Image(data=content, format="jpeg", width=310))
        display(HTML(self.prediction_html(index, threshold, reveal)))
        fig = self.sample_figure(index, threshold)
        display_figure(fig)
        plt.close(fig)

    def sample_view(self):
        initial = self.initial_sample_index()
        self.sample_control = W.Dropdown(options=[(f"Imagem {s['id']+1} de {len(self.samples)}",s["id"]) for s in self.samples], value=initial, description="Exemplo:")
        self.threshold_control = W.FloatSlider(value=.5,min=.05,max=.95,step=.05,description="Limiar:",readout_format=".2f",continuous_update=False,layout=W.Layout(width="95%"))
        self.label_control = W.Checkbox(value=False,description="Revelar classe real")
        next_button = W.Button(description="Próxima imagem")
        self.photo = W.Image(format="jpeg",layout=W.Layout(width="310px",max_height="290px",object_fit="contain"))
        self.photo_note = W.HTML()
        self.prediction_output = W.HTML()
        self.sample_plot = W.Output()
        def update(change=None):
            state = self.sample_state(self.sample_control.value,self.threshold_control.value)
            content, note = self.photo_data(self.sample_control.value)
            self.photo.value = content or b""
            self.photo_note.value = note
            self.prediction_output.value = self.prediction_html(self.sample_control.value, self.threshold_control.value, self.label_control.value)
            with self.sample_plot:
                self.sample_plot.clear_output(wait=True)
                fig = self.sample_figure(self.sample_control.value,self.threshold_control.value)
                display_figure(fig)
                plt.close(fig)
        def next_image(_):
            self.sample_control.value = (self.sample_control.value+1)%len(self.samples)
        def selected(change):
            self.label_control.value = False
            update()
        self.sample_control.observe(selected,names="value")
        self.threshold_control.observe(update,names="value")
        self.label_control.observe(update,names="value")
        next_button.on_click(next_image)
        update()
        left=W.VBox([self.photo,self.photo_note,self.prediction_output],layout=W.Layout(width="330px"))
        return W.VBox([W.HBox([self.sample_control,next_button],layout=W.Layout(flex_flow="row wrap")),
            self.threshold_control,self.label_control,W.HBox([left,self.sample_plot],layout=W.Layout(flex_flow="row wrap"))])

    def result_figure(self):
        fig,axes=plt.subplots(1,3,figsize=(11,3.5))
        for ax,method in zip(axes,"ABC"):
            matrix=self.rows[method]["test_confusion_matrix"]
            ax.imshow(matrix,cmap="Blues",vmin=0,vmax=max(sum(matrix,[])))
            for i in range(2):
                for j in range(2):
                    ax.text(j,i,str(matrix[i][j]),ha="center",va="center",fontsize=16,
                            color="white" if matrix[i][j]>32 else INK)
            ax.set_xticks([0,1],["Gato","Cão"]);ax.set_yticks([0,1],["Gato","Cão"])
            ax.set_xlabel("Classe prevista");ax.set_ylabel("Classe real");ax.set_title(f"{method} · {NAMES[method]}")
        fig.tight_layout()
        return fig

    def result_table(self,payload=None):
        rows=(payload or self.payload)["rows"]
        body=""
        for r in rows:
            m=r["test_confusion_matrix"];correct=m[0][0]+m[1][1]
            body+=f'<tr><td>{r["experiment"]} · {NAMES[r["experiment"]]}</td><td>{r["epochs_run"]} / {r["best_epoch"]}</td><td>{correct}/{r["n_test"]}</td><td>{number(r["test_accuracy"]*100)}%</td><td>{number(r["test_f1"],3)}</td><td>{number(r["cumulative_training_seconds"])} s</td></tr>'
        return HTML('<table style="border-collapse:collapse;width:100%"><thead><tr><th>Estratégia</th><th>Épocas / checkpoint</th><th>Acertos</th><th>Acurácia</th><th>F1 cão</th><th>Tempo acumulado</th></tr></thead><tbody>'+body+'</tbody></table>')

    def results_view(self):
        display(self.result_table())
        fig=self.result_figure();display_figure(fig);plt.close(fig)
        b,c=self.rows["B"],self.rows["C"]
        delta=round((c["test_accuracy"]-b["test_accuracy"])*c["n_test"])
        display(HTML(f"<p><b>{delta} acertos líquidos adicionais em C</b>, nesta execução. Uma imagem não representa o conjunto. As métricas oficiais usam limiar 0,50.</p>"))

    def history_figure(self, key="loss"):
        if key not in {"loss", "accuracy"}:
            raise ValueError("Use loss ou accuracy")
        fig,axes=plt.subplots(1,3,figsize=(11,3.2))
        for ax,method in zip(axes,"ABC"):
            with (self.root/f"results/metrics/{method}_history.csv").open(newline="") as stream:data=list(csv.DictReader(stream))
            x=[int(r["epoch"]) for r in data]
            ax.plot(x,[float(r[key]) for r in data],"o-",label="Treino",color=TEAL)
            ax.plot(x,[float(r["val_"+key]) for r in data],"s--",label="Validação",color=ORANGE)
            ax.set_title(f"{method} · {NAMES[method]}");ax.set_xlabel("Época da etapa")
            if len(x)<=10:ax.set_xticks(x)
            else:
                from matplotlib.ticker import MaxNLocator
                ax.xaxis.set_major_locator(MaxNLocator(nbins=6,integer=True))
            ax.legend()
            if key=="accuracy":ax.set_ylim(0,1)
        axes[0].set_ylabel("Perda BCE" if key=="loss" else "Acurácia")
        fig.tight_layout()
        return fig

    def history_static(self, key="loss"):
        fig = self.history_figure(key)
        display_figure(fig)
        plt.close(fig)

    def history_view(self):
        self.history_control=W.ToggleButtons(options=[("Perda","loss"),("Acurácia","accuracy")],value="loss")
        out=W.Output()
        def update(change=None):
            key=self.history_control.value
            with out:
                out.clear_output(wait=True)
                self.history_static(key)
        self.history_control.observe(update,names="value");update()
        return W.VBox([self.history_control,out])

    def cost_figure(self,cumulative=True):
        fig,ax=plt.subplots(figsize=(8,3.2))
        values=[self.rows[k]["cumulative_training_seconds" if cumulative else "stage_training_seconds"] for k in "ABC"]
        first=[self.rows[k]["stage_training_seconds"] for k in "AB"]+[self.rows["B"]["stage_training_seconds"] if cumulative else self.rows["C"]["stage_training_seconds"]]
        ax.barh(list("ABC"),first,color=TEAL,label="Treinamento inicial" if cumulative else "Etapa isolada")
        if cumulative:ax.barh(["C"],[self.rows["C"]["stage_training_seconds"]],left=[first[2]],color=ORANGE,label="Ajuste adicional")
        for i,value in enumerate(values):ax.text(value+.7,i,number(value)+" s",va="center")
        ax.set_xlim(0,max(values)*1.2);ax.set_xlabel("Tempo de model.fit na CPU registrada (s)")
        ax.set_title("Custo acumulado" if cumulative else "Duração isolada de cada etapa")
        ax.invert_yaxis();ax.spines[["top","right"]].set_visible(False);ax.legend();fig.tight_layout()
        return fig

    def cost_view(self):
        self.cost_control=W.ToggleButtons(options=[("Custo acumulado",True),("Etapa isolada",False)],value=True)
        out=W.Output();message=W.HTML()
        def update(change=None):
            with out:
                out.clear_output(wait=True)
                fig=self.cost_figure(self.cost_control.value);display_figure(fig);plt.close(fig)
            b,c=self.rows["B"],self.rows["C"]
            message.value=f'<p>Para obter C: <b>{number(b["stage_training_seconds"])} + {number(c["stage_training_seconds"])} = {number(c["cumulative_training_seconds"])} s</b>. O pré-treinamento externo do ImageNet não entra nesses tempos.</p>'
        self.cost_control.observe(update,names="value");update()
        return W.VBox([self.cost_control,out,message])

    def cost_static(self, cumulative=True):
        fig = self.cost_figure(cumulative)
        display_figure(fig)
        plt.close(fig)
        b,c = self.rows["B"], self.rows["C"]
        print(f'Para obter C: {number(b["stage_training_seconds"])} + {number(c["stage_training_seconds"])} = {number(c["cumulative_training_seconds"])} s. Pré-treinamento externo não incluído.')

    def diagnostics_view(self):
        """Compare the archived failure with the currently selected checkpoint."""
        import numpy as np
        current = np.array([s["p"]["A"] for s in self.samples])
        old_file = self.root/"results/archive/pilot_20261020/metrics/A_predictions.csv"
        records = [("A atual", current)]
        if old_file.is_file():
            with old_file.open(newline="") as stream:
                original = np.array([float(r["p_dog"]) for r in csv.DictReader(stream)])
            records.insert(0,("Piloto original",original))
        body="".join(f'<tr><td>{label}</td><td>{len(p)}</td><td>{number(float(p.min()),9)}</td><td>{number(float(p.max()),9)}</td><td>{len(np.unique(p))}</td></tr>' for label,p in records)
        display(HTML('<table><thead><tr><th>Checkpoint A</th><th>Imagens</th><th>Sigmoid mínima</th><th>Sigmoid máxima</th><th>Valores distintos</th></tr></thead><tbody>'+body+'</tbody></table>'))
        with (self.root/'results/metrics/A_history.csv').open(newline="") as stream:
            history=list(csv.DictReader(stream))
        if history and 'val_probability_std' in history[0]:
            epochs=[int(r['epoch']) for r in history]
            fig,ax=plt.subplots(figsize=(9,3.2))
            ax.plot(epochs,[float(r['val_probability_std']) for r in history],color=TEAL,marker='.',label='Desvio padrão na validação')
            best=self.rows['A']['best_epoch']
            ax.axvline(best,color=ORANGE,linestyle='--',label=f'Checkpoint: época {best}')
            ax.set_xlabel('Época de A');ax.set_ylabel('Dispersão das saídas sigmoid')
            ax.set_title('A saída deixa de ser constante? Diagnóstico na validação')
            ax.legend();fig.tight_layout();display_figure(fig);plt.close(fig)
        display(HTML('<p>A dispersão é um diagnóstico; o checkpoint é escolhido pela <b>menor perda de validação</b>. Variar as saídas não garante classificação correta. A revisão reutiliza um teste já inspecionado e continua exploratória.</p>'))
