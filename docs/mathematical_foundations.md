# Fundamentação matemática de Transfer Learning

[Início](../README.md) · [Guia de aprendizado](learning-guide.md) · [Notebook](../notebooks/transfer_learning_demo.ipynb)

Este texto desenvolve a formulação de domínio e tarefa, os objetivos de
otimização e as hipóteses de generalização. A notação é conectada às estratégias
do laboratório: treinamento do zero, extração de características e ajuste fino.
Para acompanhar as derivações, use noções de álgebra linear, derivadas e
probabilidade. A derivação da cabeça logística tem finalidade didática.

## Motivações e disponibilidade de rótulos

Rótulos podem exigir especialistas, aquisição e revisão; um orçamento pequeno
limita aprender toda a representação no destino. Reutilizar parâmetros oferece
uma inicialização ou uma restrição de otimização que vale testar quando a origem
aprendeu padrões úteis ao destino. O custo externo de pré-treinamento continua
existindo. Essas motivações não garantem melhor generalização nem substituem
uma curva de desempenho em função do número de rótulos.

| Dados no destino | Objetivo possível | Relação com transferência |
|---|---|---|
| Poucos exemplos rotulados | Risco supervisionado sobre a parte rotulada | Base pré-treinada fixa ou parcialmente ajustável. |
| Parte rotulada e muitos exemplos sem rótulo | Termo supervisionado mais objetivo não supervisionado/consistência | Pode combinar com uma representação pré-treinada. |
| Nenhum rótulo manual | Pré-treinamento autossupervisionado ou adaptação não supervisionada de domínio sob hipóteses | A cabeça supervisionada do piloto não pode ser ajustada pela BCE sem rótulos. |

Auto-supervisão e transferência respondem a perguntas diferentes: de onde vem
o sinal de aprendizagem e qual conhecimento é reutilizado. SimCLR aprende uma
representação contrastiva sem rótulos manuais nessa etapa; sua avaliação por
classificador linear usa rótulos. FixMatch combina exemplos rotulados com
consistência/pseudorrótulos em não rotulados. Zero-shot, exemplificado por CLIP,
requer um modelo pré-treinado compatível e uma especificação das classes; não
equivale a aprender sem qualquer supervisão externa. Esses métodos não foram
implementados no piloto.

Fontes: [Pan e Yang (2010)](https://doi.org/10.1109/TKDE.2009.191),
[SimCLR — Chen et al. (2020)](https://proceedings.mlr.press/v119/chen20j.html),
[FixMatch — Sohn et al. (2020)](https://proceedings.neurips.cc/paper/2020/hash/06964dce9addb1c5cb5d6e3d9838f733-Abstract.html)
e [CLIP — Radford et al. (2021)](https://proceedings.mlr.press/v139/radford21a.html).

Do zero, inicialização e aprendizagem da representação ocorrem no destino.
Extração fixa a representação externa e ajusta a cabeça. Ajuste fino permite
adaptar parte da representação, ampliando as variáveis e o risco de sobreajuste.
Quantidade de rótulos, proximidade dos domínios, capacidade e orçamento orientam
a comparação; validação e teste têm papéis separados. As seções a seguir
formalizam essas escolhas, sem afirmar um vencedor universal.

## 1. Domínio, tarefa e amostra

Adotamos a distinção de [Pan e Yang (2010)](https://doi.org/10.1109/TKDE.2009.191),
expressando o alvo preditivo por uma distribuição condicional:

\[
\mathcal D_j=(\mathcal X_j,P_j^X),\qquad
\mathcal T_j=(\mathcal Y_j,P_j(Y\mid X)),\qquad j\in\{S,T\}.
\]

| Símbolo | Significado |
|---|---|
| S, T | Origem e destino |
| \(\mathcal X_j\), \(\mathcal Y_j\) | Espaços de entradas e rótulos |
| \(P_j^X\) | Distribuição marginal das entradas |
| \(S_T=\{(x_i,y_i)\}_{i=1}^{n}\) | Amostra finita de treinamento do destino |
| \(\theta\), \(\phi\) | Parâmetros da base e da cabeça |
| \(\theta_S\) | Base pré-treinada na origem |
| \(\hat R_T\), \(R_T\) | Risco empírico e populacional, com a perda especificada |

Transferência utiliza conhecimento da origem para apoiar o aprendizado no
destino quando domínio, tarefa ou ambos diferem. No estudo, ImageNet fornece
supervisão multiclasse e o destino tem rótulos binários. Essa troca de tarefa
impede reduzir o caso automaticamente a *covariate shift*, que supõe uma
relação condicional preservada em espaços compatíveis. A amostra não é o domínio.

## 2. Preditor e função de perda

Na inferência, depois de pré-processamento, MobileNetV2 e média global:

\[
z=h(x;\theta)\in\mathbb R^{1280},\qquad
\phi=(w,b),\qquad
p=f(x;\theta,\phi)=\sigma(w^\top z+b),\quad
\sigma(t)=\frac{1}{1+e^{-t}}.
\]

\[
\hat y=g(x;\theta,\phi)=\mathbf 1\{p\ge 0.5\},\qquad
y=1\ \text{significa cão}.
\]

A cabeça possui 1280 pesos e um viés. BN usa seus estados de inferência e dropout
fica desligado nessa expressão. A arquitetura vem de
[Sandler et al. (2018)](https://doi.org/10.1109/CVPR.2018.00474).

Usamos entropia cruzada binária e seu risco empírico básico:

\[
\ell(y,p)=-y\log p-(1-y)\log(1-p),\qquad
\hat R_T(\theta,\phi)=\frac1n\sum_{i=1}^n
\ell\left(y_i,f(x_i;\theta,\phi)\right).
\]

Os slides mostram essa forma para localizar as variáveis. O treinamento real
também usa augmentation e dropout. Em B/C, com BN fixa, o objetivo estocástico
idealizado correspondente é

\[
\hat R_T^{\mathrm{train}}(\theta,\phi)=\frac1n\sum_{i=1}^n
\mathbb E_{a,\xi}\left[
\ell\left(y_i,f_{\xi}(a(x_i);\theta,\phi)\right)\right].
\]

Aqui \(a\) é uma transformação de treinamento e \(\xi\) é a máscara de dropout.
O algoritmo aproxima gradientes usando minibatches e realizações aleatórias.
Não adicionamos uma penalização quadrática de proximidade à origem ao objetivo
implementado. O controle de C usa inicialização, congelamento, taxa e checkpoint.
Em A, BN em treinamento introduz dependência das estatísticas do minibatch, que
essa expressão por exemplo não explicita.

## 3. Três problemas de otimização

As expressões indicam objetivos a aproximar por treinamento, sem pressupor que
o Adam finito encontre mínimos globais.

\[
\begin{array}{lll}
\text{A:}&\displaystyle\min_{\theta,\phi}\hat R_T(\theta,\phi),
& (\theta^0,\phi^0)\ \text{aleatórios};\\[6pt]
\text{B:}&\displaystyle\min_{\phi}\hat R_T(\theta_S,\phi),
&\theta=\theta_S;\\[6pt]
\text{C:}&\displaystyle\min_{\theta_2,\phi}
\hat R_T(\theta_{1,S},\theta_2,\phi),
&(\theta_2^0,\phi^0)=(\theta_{2,S},\phi_B^*).
\end{array}
\]

Em C, \(\theta_1\) reúne parâmetros fixos, incluindo BN, e \(\theta_2\) reúne
convoluções liberadas a partir de `block_13_expand`. \(\phi_B^*\) identifica a
cabeça do checkpoint escolhido pela validação, não um ótimo global certificado.
Como B conserva a base, seus pesos continuam iguais aos da origem.

Congelamento impõe \(\Delta\theta=0\). Isso **não exige**
\(\nabla_\theta\hat R_T=0\). Um modo de representar as atualizações é

\[
\vartheta^{k+1}=\vartheta^k-\eta\,m\odot u^k,
\qquad \vartheta=(\theta,\phi),\quad m_j\in\{0,1\}.
\]

\(u^k\) é a direção produzida pelo Adam, incluindo momentos, correção de viés e
escala adaptativa. A máscara zera coordenadas fixas. É uma representação das
atualizações: Keras exclui essas variáveis do otimizador. Não equivale a afirmar
que usamos SGD puro. Em C, recompilamos com **novo Adam**, taxa \(10^{-5}\), após
B usar \(10^{-3}\). Os momentos reiniciam, os pesos continuam do checkpoint.
O [guia Keras](https://keras.io/guides/transfer_learning/) documenta esse cuidado.

## 4. Por que a cabeça logística é convexa

Fixe a representação e escreva \(v_i=[h(x_i;\theta_S);1]\) e
\(q=[w;b]\). Então \(t_i=q^\top v_i\), \(p_i=\sigma(t_i)\) e

\[
L(q)=\frac1n\sum_i\left[\log(1+e^{q^\top v_i})-y_iq^\top v_i\right].
\]

\[
\nabla_qL=\frac1n\sum_i(p_i-y_i)v_i,\qquad
\nabla_q^2L=\frac1n\sum_i p_i(1-p_i)v_iv_i^\top\succeq0.
\]

Para qualquer vetor \(r\),
\(r^\top\nabla^2Lr=\frac1n\sum_i p_i(1-p_i)(r^\top v_i)^2\ge0\).
Logo, o objetivo é convexo em \(q\). Pode não ser estritamente convexo. Em dados
separáveis sem regularização, o ínfimo pode não ser atingido por pesos finitos.

Augmentation e dropout antes da camada afim produzem características aleatórias
independentes de \(q\). Condicionado a cada realização, o argumento vale, e a
expectativa preserva convexidade. Isso não garante convergência em três épocas,
calibração ou generalização. Liberar \(\theta_2\) em C recupera um problema
geralmente não convexo. Sob a mesma função de perda e a mesma política de BN,
ampliar variáveis não aumenta o ínfimo de treinamento, pois a solução anterior
continua factível. O algoritmo e o risco de teste não herdam essa garantia.

## 5. Batch Normalization e estados de inferência

Para uma ativação \(a\), a operação em inferência é

\[
\operatorname{BN}(a)=\gamma\frac{a-\mu_S}{\sqrt{v_S+\epsilon}}+\beta.
\]

\(v_S\) representa a variância armazenada. Em B/C preservamos os parâmetros afins
\(\gamma,\beta\) e os estados \(\mu_S,v_S\). `training=False` escolhe o modo de
inferência, enquanto `trainable=False` exclui variáveis treináveis. A derivada em
relação à entrada ainda permite atualizar convoluções liberadas. A usa BN em
treinamento, o que é um fator adicional da comparação.
Referências: [Ioffe e Szegedy (2015)](https://proceedings.mlr.press/v37/ioffe15.html)
e [Keras](https://keras.io/guides/transfer_learning/).

## 6. Generalização e transferência negativa

Para o classificador binário \(g\), o risco de erro populacional é

\[
R_T(g)=\mathbb E_{(X,Y)\sim P_T}\mathbf1\{g(X)\ne Y\}.
\]

Esse risco zero-um difere da BCE. O teste estima seu valor após seleção pela
validação. Para um referencial sem transferência \(g_0\), uma definição operacional
de piora é \(\Delta=R_T(g_{TL})-R_T(g_0)>0\), com recursos e procedimentos
explicitados. Não inferimos transferência negativa apenas por C ficar abaixo de
B em alguma execução. A pertinência da origem e os protocolos são discutidos
nas revisões de [Zhao et al. (2024)](https://doi.org/10.1016/j.eswa.2023.122807) e
[Plested et al. (2026)](https://doi.org/10.1007/s10462-026-11491-z).

## 7. Perspectiva teórica de adaptação de domínio

O resultado clássico de [Ben-David et al. (2010)](https://doi.org/10.1007/s10994-009-5152-4)
oferece a seguinte forma populacional para classificação binária, espaços comuns
de entrada/rótulo e uma classe de hipóteses \(\mathcal H\):

\[
R_T(g)\le R_S(g)+\frac12d_{\mathcal H\Delta\mathcal H}(P_S^X,P_T^X)+\lambda,
\qquad g\in\mathcal H,
\]

\[
d_{\mathcal H\Delta\mathcal H}
=2\sup_{h,h'\in\mathcal H}\left|
\Pr_S[h(X)\ne h'(X)]-\Pr_T[h(X)\ne h'(X)]\right|,
\qquad
\lambda=\inf_{h\in\mathcal H}(R_S(h)+R_T(h)).
\]

O limite relaciona o erro de origem à divergência percebida pela classe de
hipóteses e à existência de uma hipótese compatível com ambos os domínios.
Esta é a forma com distribuições populacionais. Versões estimadas de amostras
exigem termos de complexidade e confiança adicionais. Não omitimos esses termos
de uma alegação empírica: não estamos fazendo tal alegação.

O ImageNet multiclasse e a tarefa binária não satisfazem diretamente o espaço
comum de rótulos dessa formulação. Não calculamos divergência ou \(\lambda\).
Portanto, o limite oferece uma perspectiva para discutir condições de
transferência, sem certificar esta CNN ou prever os números do piloto.

## 8. Relação com a literatura e o experimento

[Yosinski et al. (2014)](https://proceedings.neurips.cc/paper_files/paper/2014/hash/532a2f85b6977104bc93f8580abbb330-Abstract.html)
mostram que especialização e coadaptação influenciam a transferência entre
camadas. [Kornblith et al. (2019)](https://openaccess.thecvf.com/content_CVPR_2019/html/Kornblith_Do_Better_ImageNet_Models_Transfer_Better_CVPR_2019_paper.html)
examinam como o desempenho de origem e a configuração afetam a transferência.
Essas evidências motivam validação no destino. Não determinam nosso bloco 13.

No piloto, A/B/C acertaram 64/118/121 imagens em um teste comum de 128 exemplos.
Uma semente, poucas épocas e políticas diferentes de BN limitam inferências.
B/C também herdam supervisão externa. O custo de C é cumulativo e A pode estar
longe da convergência. Veja [metodologia](methodology.md),
[resultados](../results/REPORT.md) e [bibliografia](../presentation/references.bib).
