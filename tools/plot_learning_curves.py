"""Replot learning curves with readable epoch ticks and checkpoint markers."""
import argparse,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import pandas as pd


def plot(root):
    root=Path(root)
    rows=json.loads((root/'metrics/summary.json').read_text(encoding='utf-8'))
    for key,label in [('loss','Perda BCE'),('accuracy','Acurácia')]:
        fig,axes=plt.subplots(1,3,figsize=(13,3.7),sharey=True)
        for ax,row in zip(axes,rows):
            h=pd.read_csv(root/f'metrics/{row["experiment"]}_history.csv')
            step=max(1,len(h)//10)
            ax.plot(h.epoch,h[key],color='#087e8b',marker='o',markevery=step,label='Treino com augmentation')
            ax.plot(h.epoch,h['val_'+key],color='#b96327',marker='s',markevery=step,label='Validação')
            ax.axvline(row['best_epoch'],color='#526772',linestyle=':',label='Checkpoint por val_loss')
            ax.set_title(f'{row["experiment"]} · {row["epochs_run"]} épocas, melhor = {row["best_epoch"]}')
            ax.set_xlabel('Época da etapa')
            ax.xaxis.set_major_locator(MaxNLocator(nbins=6,integer=True))
            if key=='accuracy':ax.set_ylim(0,1.03)
            ax.grid(alpha=.15)
        axes[0].set_ylabel(label)
        handles,labels=axes[0].get_legend_handles_labels()
        fig.legend(handles,labels,loc='lower center',ncol=3,bbox_to_anchor=(.5,-.02))
        fig.suptitle('Revisão de BN · orçamentos distintos · C continua B')
        fig.tight_layout(rect=(0,.07,1,.94))
        fig.savefig(root/f'figures/{key}_curves.png',dpi=220,bbox_inches='tight',facecolor='white')
        plt.close(fig)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',default='results')
    plot(parser.parse_args().root)
