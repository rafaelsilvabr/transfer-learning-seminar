/** Recria PPTX, notas e roteiro a partir dos resultados REAIS promovidos.
 * Dependência de autoria: @oai/artifact-tool. Não é necessária para treinar.
 * Configurar ARTIFACT_TOOL_PATH, PRESENTATION_SKILL_DIR e RUNTIME_PYTHON.
 */
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const BUILD = path.join(ROOT, '.build', 'presentation');
const artifactPath = process.env.ARTIFACT_TOOL_PATH;
if (!artifactPath) throw new Error('Defina ARTIFACT_TOOL_PATH para o módulo artifact_tool.mjs');
process.env.RUNTIME_NODE_MODULES ??= path.resolve(path.dirname(artifactPath), '../../..');
const { Presentation, PresentationFile } = await import(pathToFileURL(artifactPath).href);
const skill = process.env.PRESENTATION_SKILL_DIR;
if (!skill || !process.env.RUNTIME_PYTHON) throw new Error('Defina PRESENTATION_SKILL_DIR e RUNTIME_PYTHON');
const { finalizePresentation, applyPresentationChartFont } = await import(pathToFileURL(path.join(skill, 'container_tools/artifact_tool_utils.mjs')).href);
await fs.mkdir(BUILD, { recursive: true });
const rows = JSON.parse(await fs.readFile(path.join(ROOT, 'results/metrics/summary.json'), 'utf8'));
const environment = JSON.parse(await fs.readFile(path.join(ROOT, 'results/metrics/environment.json'), 'utf8'));
if (environment.run_kind !== 'exploratory_pilot' || rows[0].n_train !== 256 || rows[0].n_validation !== 64 || rows[0].n_test !== 128 ||
    rows.map(r=>r.epochs_run).join('/') !== '3/3/2') {
  throw new Error('O roteiro foi escrito para o piloto 256/64/128 e 3/3/2 épocas. Atualize content.json e o protocolo do slide 24 antes de usar outro perfil.');
}
const content = JSON.parse(await fs.readFile(path.join(ROOT, 'presentation/content.json'), 'utf8'));
if (content.length !== 32 || content.reduce((n, s) => n + s.seconds, 0) !== 2700) throw new Error('Contagem ou duração incorreta');
const P = Presentation.create({ slideSize: { width: 1280, height: 720 } });
const C = { ink: '#16313F', muted: '#526772', teal: '#087E8B', orange: '#B96327', blue: '#DCECF1', cream: '#F8FAF9', paleOrange: '#F5E4D7', line: '#CFDADD', white: '#FFFFFF' };
const font = 'Arial';
const fmt = v => (v * 100).toFixed(1).replace('.', ',') + '%';

function text(s, value, x, y, w, h, size=28, color=C.ink, bold=false, align='left') {
  const box = s.shapes.add({ geometry: 'textbox', position: { left:x, top:y, width:w, height:h }, fill:'none', line:{fill:'none', width:0} });
  box.text = value;
  box.text.style = { typeface:font, fontSize:size, color, bold, alignment:align, verticalAlignment:'middle', wrap:true };
  box.text.insets = 0;
  return box;
}
function equation(s,value,x,y,w,h,size=39,color=C.ink) {
 const b=text(s,value,x,y,w,h,size,color);
 b.text.style={typeface:'Cambria Math',fontSize:size,color,alignment:'left',verticalAlignment:'middle',wrap:true};
 return b;
}
function minimize(s,variables,expression,x,y,w) {
 equation(s,'min',x,y,95,55,42);
 equation(s,variables,x-8,y+49,112,38,25);
 equation(s,expression,x+115,y,w-115,64,42);
}
function node(s, value, x,y,w,h, active=false) {
  const box = s.shapes.add({ geometry:'rect', position:{left:x,top:y,width:w,height:h}, fill:active ? C.paleOrange : C.blue, line:{fill:active ? C.orange : C.teal, width:1.5} });
  box.text=value;
  box.text.style={typeface:font,fontSize:25,bold:true,color:C.ink,alignment:'center',verticalAlignment:'middle',wrap:true};
  box.text.insets=12;
  return box;
}
function connect(s,a,b) { s.shapes.connect(a,b,{kind:'straight',fromSide:'right',toSide:'left',line:{fill:C.muted,width:2},tail:{type:'triangle',width:'med',length:'med'}}); }
function arrow(s,x1,y1,x2,y2) {
 return s.shapes.add({geometry:'connector',kind:'straight',position:{left:x1,top:y1,width:x2-x1,height:y2-y1},line:{fill:C.muted,width:3},tail:{type:'triangle',width:'med',length:'med'}});
}
async function picture(s,name,x,y,w,h,alt) {
 const bytes=await fs.readFile(path.join(ROOT,'presentation/assets',name));
 return s.images.add({blob:bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),contentType:'image/png',alt,fit:'contain',position:{left:x,top:y,width:w,height:h}});
}
function slide(number, source='') {
  const s=P.slides.add(); s.background.fill=C.cream;
  if(number!==1) text(s,content[number-1].title,72,47,1120,96,44,C.ink,true);
  text(s, String(number).padStart(2,'0'),1170,664,40,26,18,C.muted,false,'right');
  if(source) text(s,source,72,656,1050,35,17,C.muted);
  s.speakerNotes.text='FALA SUGERIDA:\n'+content[number-1].speech+'\n\nORIENTAÇÃO:\n'+content[number-1].cue+'\n\nNOTAS E FONTES:\n'+content[number-1].notes;
  return s;
}
function table(s, values, x,y,w,h, widths) {
  const t=s.tables.add({rows:values.length,columns:values[0].length,left:x,top:y,width:w,height:h,values,columnWidths:widths});
  t.borders.assign({fill:C.line,width:1,style:'solid'});
  for(let r=0;r<values.length;r++) for(let c=0;c<values[0].length;c++) {
    const cell=t.getCell(r,c);
    cell.fill=r===0 ? C.ink : (r%2 ? C.white : C.cream);
    cell.text.style={typeface:font,fontSize:r===0?23:24,color:r===0?C.white:C.ink,bold:r===0,alignment:c===0?'left':'center'};
  }
  return t;
}

// 1. Capa tipográfica. Sem elementos decorativos ou autoria presumida.
{
 const s=slide(1);
 text(s,'Transfer Learning\nem redes neurais',72,150,720,190,65,C.ink,true);
 text(s,'Fundamentos, técnicas\ne aplicações',76,369,690,105,36,C.teal);
 text(s,'Seminário de doutorado em Redes Neurais\nClassificação de imagens com MobileNetV2',76,524,710,85,25,C.muted);
 await picture(s,'cats-and-dogs.png',808,196,400,400,'Ilustração de um gato e um cão, as duas classes da demonstração');
 text(s,'Exemplos ilustrativos',818,606,380,30,20,C.muted,false,'center');
}
// 2. Aplicações como ponto de partida para a exposição.
{
 const s=slide(2,'Kermany et al. (2018), Mohanty et al. (2016), Jean et al. (2016). Ilustração conceitual gerada.');
 text(s,'Imagens médicas',72,170,365,45,29,C.teal,true,'center');
 text(s,'Agricultura',457,170,365,45,29,C.teal,true,'center');
 text(s,'Imagens de satélite',842,170,365,45,29,C.teal,true,'center');
 await picture(s,'application-context.png',72,225,1136,335,'Ilustração conceitual de exame de retina, folhas e paisagem vista de cima, sem dados dos artigos');
 text(s,'Conhecimento visual prévio para aprender uma nova tarefa',72,575,1136,50,32,C.ink,true);
}
// 3. Exemplo publicado de transferência para exames de retina.
{
 const s=slide(3,'Kermany et al. (2018), Cell. DOI: 10.1016/j.cell.2018.02.010');
 text(s,'Problema: classificar exames de retina por OCT',72,169,1136,60,34,C.teal,true);
 const a=node(s,'Base pré-treinada\nno ImageNet',72,294,320,110);
 const b=node(s,'Representação\ndo exame',480,294,320,110);
 const c=node(s,'Nova decisão\nClasses de OCT',888,294,320,110,true);
 connect(s,a,b);connect(s,b,c);
 text(s,'Utilidade: reaproveitar características para uma tarefa especializada',72,463,1136,77,31,C.ink,true);
 text(s,'A validade precisa ser avaliada no contexto do destino',72,583,1136,45,29,C.muted);
}
// 4. Exemplo agrícola com a limitação de generalização visível.
{
 const s=slide(4,'Mohanty, Hughes e Salathé (2016), Frontiers in Plant Science. DOI: 10.3389/fpls.2016.01419');
 text(s,'Problema: reconhecer cultura e doença em fotografias de folhas',72,163,1136,80,33,C.teal,true);
 const a=node(s,'Redes do\nImageNet',72,294,320,110);
 const b=node(s,'Adaptação\nàs folhas',480,294,320,110,true);
 const c=node(s,'Classes do\nPlantVillage',888,294,320,110,true);
 connect(s,a,b);connect(s,b,c);
 text(s,'Utilidade: iniciar o aprendizado com padrões visuais já aprendidos',72,461,1136,80,31,C.ink,true);
 text(s,'Coleta controlada e imagens externas podem produzir resultados diferentes',72,581,1136,58,28,C.orange,true);
}
// 5. Exemplo de transferência por tarefa intermediária.
{
 const s=slide(5,'Jean et al. (2016), Science. DOI: 10.1126/science.aaf7894. Fluxo resumido do estudo.');
 text(s,'Problema: estimar indicadores onde pesquisas locais são escassas',72,163,1136,80,33,C.teal,true);
 const a=node(s,'Inicialização\nImageNet',72,294,320,110);
 const b=node(s,'Prever luz noturna\na partir do dia',480,294,320,110,true);
 const c=node(s,'Características para\nestimar indicadores',888,294,320,110,true);
 connect(s,a,b);connect(s,b,c);
 text(s,'Tarefa intermediária com supervisão disponível',72,463,1136,50,32,C.ink,true);
 text(s,'Destino: consumo e bens, usando dados de pesquisas locais',72,544,1136,70,30,C.muted);
}
// 6. Transferência direta de CNNs entre mercados financeiros.
{
 const s=slide(6,'Jiang, Kelly e Xiu (2023), The Journal of Finance. DOI: 10.1111/jofi.13268, seção V.A.');
 text(s,'Problema: usar padrões aprendidos onde há mais dados',72,166,1136,65,33,C.teal,true);
 const a=node(s,'CNN treinada\ncom ações dos EUA',72,294,320,110);
 const b=node(s,'Pesos preservados\nTransferência direta',480,294,320,110);
 const c=node(s,'Previsões em\noutros mercados',888,294,320,110);
 connect(s,a,b);connect(s,b,c);
 text(s,'Entrada: imagens de históricos de preço e volume',72,462,1136,55,31,C.ink,true);
 text(s,'O estudo compara transferência direta e treinamento local',72,546,1136,70,30,C.muted);
}
// 7. Transferência entre cidades para previsão de tráfego de rede celular.
{
 const s=slide(7,'Wu et al. (2022), IEEE/ACM Transactions on Networking. DOI: 10.1109/TNET.2021.3136707');
 text(s,'Problema: prever tráfego celular em uma cidade com poucos dados',72,162,1136,85,33,C.teal,true);
 const a=node(s,'Cidade de origem\nHistórico abundante',72,294,320,110);
 const b=node(s,'Transferir e adaptar\npadrões de tráfego',480,294,320,110,true);
 const c=node(s,'Cidade de destino\nHistórico limitado',888,294,320,110,true);
 connect(s,a,b);connect(s,b,c);
 text(s,'Conhecimento: dinâmica espacial e temporal da demanda',72,459,1136,60,31,C.ink,true);
 text(s,'Utilidade: apoiar planejamento e provisionamento de recursos',72,548,1136,70,30,C.muted);
}
// 8. Diagrama de custo: condições de origem e adaptação.
{
 const s=slide(8,'Iman et al. (2023), Zhao et al. (2024)');
 text(s,'Com poucos exemplos, o que a rede precisa aprender?',72,165,1100,60,33);
 text(s,'Do zero',72,282,240,55,32,C.orange,true);
 const a=node(s,'Pesos\naleatórios',331,262,230,105,true);const b=node(s,'Aprender\npadrões visuais',638,262,230,105,true);const c=node(s,'Aprender\na decisão',945,262,230,105,true);connect(s,a,b);connect(s,b,c);
 text(s,'Transferência',72,455,240,55,32,C.teal,true);
 const d=node(s,'Padrões já\naprendidos',331,435,350,105);const e=node(s,'Adaptar ao\nnovo problema',825,435,350,105,true);connect(s,d,e);
 text(s,'Azul: reutilizado. Laranja: aprendido no destino.',331,564,845,40,26,C.muted);
 text(s,'O custo do pré-treinamento existe e é compartilhado entre usos',72,612,1100,36,24,C.muted);
}
// 9. Pergunta de pesquisa e percurso do geral ao específico.
{
 const s=slide(9,'Hipótese e percurso do seminário. Exposição planejada: 45 minutos.');
 text(s,'Quando uma representação aprendida\najuda um novo problema?',72,174,1136,105,43,C.teal,true);
 text(s,'1   O que a rede reutiliza?',72,335,1136,55,32);
 text(s,'2   Quais parâmetros podem aprender?',72,423,1136,55,32);
 text(s,'3   Como avaliar o benefício no destino?',72,511,1136,55,32);
 text(s,'Intuição, formalização, implementação e evidência',72,596,1136,40,26,C.muted);
}
// 10. Primeiro a intuição sobre a decomposição.
{
 const s=slide(10,'Pan e Yang (2010), Iman et al. (2023). Diagrama conceitual.');
 text(s,'Uma imagem recebe uma representação antes da decisão',72,164,1136,55,33);
 const a=node(s,'Imagem\nRGB',72,268,210,110);
 const b=node(s,'Representação\naprendida',400,268,370,110);
 const c=node(s,'Decisão\ngato ou cão',900,268,300,110,true);connect(s,a,b);connect(s,b,c);
 text(s,'Extração de características',72,453,550,45,30,C.teal,true);
 text(s,'Preserva a representação\nAprende a nova decisão',72,512,550,95,29);
 text(s,'Ajuste fino',710,453,490,45,30,C.orange,true);
 text(s,'Adapta parte da representação\ne a nova decisão',710,512,490,95,29);
}
// 11. Formalização de domínio/tarefa, apoiada em categorias ilustrativas.
{
 const s=slide(11,'Pan e Yang (2010). S/T: origem/destino. Categorias ilustrativas, sem amostras do ImageNet.');
 text(s,'Domínio',72,169,600,40,29,C.teal,true);
 equation(s,'D = (X, Pₓ)',72,216,660,66,47);
 text(s,'Espaço de entradas e distribuição marginal',72,287,720,45,27);
 text(s,'Tarefa',72,365,600,40,29,C.orange,true);
 equation(s,'T = (Y, P(Y ∣ X))',72,410,720,66,47);
 text(s,'Rótulos e relação preditiva',72,480,720,45,27);
 await picture(s,'source-categories.png',841,174,367,245,'Categorias naturais ilustrativas, sem amostras extraídas do ImageNet');
 text(s,'ImageNet multiclasse',825,436,383,45,28,C.teal,true,'center');
 text(s,'Destino: gato ou cão',825,488,383,45,28,C.orange,true,'center');
 equation(s,'Dₛ ≠ Dₜ  ou  Tₛ ≠ Tₜ',72,570,770,64,39);
 text(s,'Conhecimento da origem apoia o aprendizado no destino',72,531,1136,38,26,C.muted);
}
// 12. Decomposição matemática do preditor.
{
 const s=slide(12,'Sandler et al. (2018), Yosinski et al. (2014). Imagem conceitual, sem ativações medidas.');
 equation(s,'z = h(x; θ) ∈ ℝ¹²⁸⁰',72,166,1136,65,43);
 equation(s,'p = f(x; θ, φ) = σ(wᵀz + b)',72,241,1136,66,43);
 text(s,'Base: θ       Cabeça: φ = (w, b)       Decisão: cão se p ≥ 0,5',72,325,1136,48,29,C.teal,true);
 await picture(s,'feature-hierarchy.png',72,395,1136,230,'Imagem, bordas, texturas, partes e objeto como esquema de representação visual');
}
// 13. Diagrama editável do bloco da arquitetura.
{
 const s=slide(13,'Sandler et al. (2018). Bloco esquemático: BN e ativações omitidas.');
 text(s,'Bloco residual invertido',72,165,1136,45,31,C.teal,true);
 const a=node(s,'Entrada',72,245,200,100);const b=node(s,'1 × 1\nExpansão',345,245,210,100);
 const c=node(s,'3 × 3\nDepthwise',628,245,210,100);const d=node(s,'1 × 1\nProjeção linear',911,245,290,100);
 connect(s,a,b);connect(s,b,c);connect(s,c,d);
 text(s,'Residual quando stride = 1 e as dimensões são compatíveis',72,372,1136,45,28,C.muted);
 const e=node(s,'MobileNetV2\nsem classificador',72,470,330,100);const f=node(s,'Média global\ne Dropout 0,2',475,470,330,100);const g=node(s,'Dense(1)\ne sigmoid',878,470,330,100,true);connect(s,e,f);connect(s,f,g);
 text(s,'RGB 160 × 160, escala [−1,1]. Vetor após média global: 1.280.',72,602,1136,40,26,C.muted);
}
// 14. A perda é introduzida antes da restrição de otimização.
{
 const s=slide(14,'BCE com logaritmo natural. Exemplo ilustrativo calculado, sem predições do piloto.');
 text(s,'Uma previsão confiante e errada recebe perda maior',72,163,1136,50,32,C.teal,true);
 equation(s,'ℓ(y,p) = −y log p − (1−y) log(1−p)',72,242,1136,70,41);
 text(s,'Exemplo: cão, y = 1',72,345,1136,45,30,C.orange,true);
 text(s,'p = 0,9       perda ≈ 0,11',72,406,540,50,32);
 text(s,'p = 0,1       perda ≈ 2,30',660,406,548,50,32);
 equation(s,'R̂ₜ(θ,φ) = (1/n) ∑ᵢ ℓ(yᵢ, f(xᵢ; θ,φ))',72,510,1136,70,39);
 text(s,'Risco empírico: média da perda no treinamento',72,601,1136,40,28,C.muted);
}
// 15. Objetivo da cabeça e restrição da base congelada.
{
 const s=slide(15,'BCE e formulação do projeto. Convexidade da cabeça: derivação no complemento matemático.');
 equation(s,'ℓ(y,p) = −y log p − (1−y) log(1−p)',72,164,1136,65,40);
 equation(s,'R̂ₜ(θ,φ) = (1/n) ∑ᵢ ℓ(yᵢ, f(xᵢ; θ,φ))',72,245,1136,65,40);
 minimize(s,'φ','R̂ₜ(θₛ, φ)',72,335,670);
 text(s,'Base fixa: Δθ = 0\nCabeça: 1.281 parâmetros',620,338,588,88,29,C.orange,true);
 await picture(s,'input-cat.png',72,452,165,165,'Gato ilustrativo de entrada, sem predição experimental');
 const base=node(s,'Base fixa\nθ = θₛ',350,480,330,95);
 const head=node(s,'Cabeça ajustável\nφ',825,480,330,95,true);
 arrow(s,242,527,345,527);connect(s,base,head);
 text(s,'Características fixas: BCE convexa em φ',350,595,805,40,28,C.teal,true);
}
// 16. Derivação progressiva da convexidade da cabeça.
{
 const s=slide(16,'Derivação da cabeça afim com BCE e características fixas. Detalhes no complemento matemático.');
 equation(s,'vᵢ = [h(xᵢ; θₛ); 1]      q = [w; b]',72,161,1136,62,39);
 equation(s,'pᵢ = σ(qᵀvᵢ)',72,234,1136,60,40);
 equation(s,'∇L(q) = (1/n) ∑ᵢ (pᵢ − yᵢ) vᵢ',72,314,1136,62,39);
 equation(s,'∇²L(q) = (1/n) ∑ᵢ pᵢ(1−pᵢ) vᵢvᵢᵀ',72,398,1136,66,39);
 equation(s,'rᵀ∇²L(q)r = (1/n) ∑ᵢ pᵢ(1−pᵢ)(rᵀvᵢ)² ≥ 0',72,490,1136,64,35);
 text(s,'Convexa na cabeça. A otimização conjunta da CNN é não convexa.',72,589,1136,47,28,C.teal,true);
}
// 17. Descongelamento parcial como ampliação das variáveis da otimização.
{
 const s=slide(17,'Keras, Transfer learning and fine-tuning. BN permanece fixa em B e C.');
 equation(s,'θ = (θ₁, θ₂)        θ₁ = θ₁,ₛ  fixo',72,162,1136,64,39);
 minimize(s,'θ₂, φ','R̂ₜ(θ₁,ₛ, θ₂, φ)',72,243,850);
 text(s,'C começa no melhor checkpoint de B',72,343,1136,40,30,C.orange,true);
 equation(s,'(θ₂⁰, φ⁰) = (θ₂,ₛ, φᴮ)',72,386,1136,56,38);
 for(const [y,label,fine] of [[468,'B',false],[559,'C',true]]) {
  text(s,label,72,y+16,100,50,31,C.ink,true);
  const a=node(s,'Blocos inferiores',200,y,285,70);const b=node(s,'Topo da base',560,y,285,70,fine);const c=node(s,'Cabeça',920,y,285,70,true);connect(s,a,b);connect(s,b,c);
 }
 text(s,'Novo Adam em C: taxa de 10⁻³ para 10⁻⁵',630,248,578,78,28,C.muted);
}
// 18. Máscara e semântica de atualização.
{
 const s=slide(18,'Formulação do protocolo do projeto. u é a direção Adam, com momentos e escala adaptativa.');
 text(s,'Congelar restringe quais coordenadas mudam',72,164,1136,55,33,C.teal,true);
 equation(s,'ϑ = (θ,φ)       ϑᵏ⁺¹ = ϑᵏ − η m ⊙ uᵏ',72,262,1136,82,43);
 text(s,'m = 0: coordenada fixa       m = 1: coordenada liberada',72,388,1136,55,29);
 equation(s,'Δθ = 0   não exige   ∇θ R̂ₜ = 0',72,470,1136,67,40,C.orange);
 text(s,'C preserva os pesos de B e reinicia os estados do Adam',72,589,1136,47,29,C.muted);
}
// 19. Parâmetros treináveis e modo de execução da BN.
{
 const s=slide(19,'Ioffe e Szegedy (2015), guia de transferência do Keras. Equação em inferência.');
 text(s,'B e C preservam a normalização aprendida na origem',72,166,1136,60,32,C.teal,true);
 equation(s,'BN(a) = γ (a − μₛ) / √(vₛ + ε) + β',72,265,1136,90,46);
 text(s,'μₛ e vₛ: média e variância armazenadas\nγ e β: parâmetros afins congelados',72,400,1136,95,31);
 text(s,'training=False preserva estatísticas de inferência',72,537,1136,45,29,C.orange,true);
 text(s,'O gradiente ainda alcança convoluções liberadas em C',72,594,1136,42,28,C.muted);
}
// 20. Síntese após a especialização matemática.
{
 const s=slide(20,'Configuração real do projeto. Mesma arquitetura de inferência, políticas de treinamento diferentes.');
 table(s,[['Etapa','Inicialização','Pesos atualizados'],['A','Aleatória','Base + cabeça'],['B','ImageNet','Só cabeça'],['C','Checkpoint de B','Topo da base + cabeça']],72,195,1136,315,[180,340,616]);
 text(s,'Custo local acumulado de C = B + ajuste adicional',72,551,1136,50,31,C.orange,true);
 text(s,'A treina BN. B e C preservam os parâmetros e estados de BN.',72,608,1136,36,25,C.muted);
}
// 21. Evidência publicada e decisão de protocolo.
{
 const s=slide(21,'Yosinski et al. (2014), Kornblith et al. (2019), Plested et al. (2026).');
 table(s,[['Trabalho','Evidência discutida','Implicação no projeto'],
 ['Yosinski et al.\n2014','Especialização e\ncoadaptação entre camadas','Validar o limite\nde descongelamento'],
 ['Kornblith et al.\n2019','Desempenho de origem\ne configuração interagem','Avaliar a transferência\nno alvo'],
 ['Plested et al.\n2026','Tamanho e similaridade\ndo alvo orientam escolhas','Selecionar o protocolo\nna validação']],72,194,1136,350,[260,428,448]);
 text(s,'As implicações são escolhas informadas pela literatura',72,575,1136,48,29,C.teal,true);
}
// 22. Risco de classificação e critério de transferência negativa.
{
 const s=slide(22,'Zhao et al. (2024), Plested et al. (2026). Ilustrações geradas, sem avaliação nessas modalidades.');
 equation(s,'Rₜ(g) = Prₜ[g(X) ≠ Y]',72,162,1136,64,42);
 equation(s,'Δ = Rₜ(gₜₗ) − Rₜ(g₀) > 0',72,239,1136,64,42,C.orange);
 text(s,'g₀: baseline sem transferência, com comparação adequada',72,311,1136,45,28,C.muted);
 await picture(s,'domain-shift.png',72,379,1136,230,'Mesmo gato em foto, desenho e imagem térmica simulada, sem experimento de transferência negativa');
 text(s,'Foto RGB',295,610,230,30,25,C.teal,true,'center');text(s,'Desenho',525,610,230,30,25,C.teal,true,'center');text(s,'Térmica simulada',755,610,230,30,25,C.teal,true,'center');
}
// 23. Teoria com as hipóteses visíveis.
{
 const s=slide(23,'Ben-David et al. (2010). Forma populacional para classificação binária e espaços comuns.');
 equation(s,'Rₜ(g) ≤ Rₛ(g) + ½ d(Pₛˣ, Pₜˣ) + λ',72,181,1136,85,43);
 text(s,'Erro na origem',72,314,1136,45,31,C.teal,true);
 text(s,'d: divergência H△H, mudança na discordância entre hipóteses',72,384,1136,50,29);
 text(s,'λ: menor erro conjunto nos dois domínios',72,461,1136,50,30);
 text(s,'ImageNet multiclasse e alvo binário exigem alinhamento adicional',72,555,1136,47,28,C.orange,true);
 text(s,'Não estimamos os termos. Versões empíricas precisam de termos adicionais.',72,608,1136,35,24,C.muted);
}
// 24. Dataset pipeline and protocol.
{
 const s=slide(24,'Fonte: TensorFlow. Configuração e manifesto arquivados no repositório.');
 text(s,'Auditoria e pools fixos de 70% / 15% / 15%',72,157,1136,50,31);
 const pool=node(s,'3.000 imagens',475,230,330,80);
 const nodes=[node(s,'Treino\n256 imagens',72,378,320,125,true),node(s,'Validação\n64 imagens',480,378,320,125),node(s,'Teste\n128 imagens',888,378,320,125)];
 for(const n of nodes) s.shapes.connect(pool,n,{kind:'elbow',fromSide:'bottom',toSide:'top',line:{fill:C.muted,width:2},tail:{type:'triangle',width:'med',length:'med'}});
 text(s,'Atualiza os pesos',72,523,320,45,27,C.orange,true,'center');text(s,'Escolhe o checkpoint',465,523,350,45,26,C.teal,true,'center');text(s,'Avalia só no final',873,523,350,45,27,C.teal,true,'center');
 text(s,'160 × 160 pixels. Épocas A/B/C: 3/3/2. Uma semente.',72,598,1136,40,26,C.muted);
}
// 25. Evidência de execução e prevenção de vazamento.
{
 const s=slide(25,'Fontes: configuração, manifesto, ambiente e checkpoints registrados no projeto.');
 text(s,'B: carregar ImageNet, congelar e compilar',72,180,1136,55,33,C.teal,true);
 text(s,'C: carregar B, liberar o topo e recompilar',72,265,1136,55,33,C.orange,true);
 text(s,'Configuração e versões identificam o ambiente\nManifesto e hashes identificam as divisões\nCheckpoint pai identifica a continuação B/C',72,375,1136,165,31);
 text(s,'Validação escolhe. Teste avalia ao final.',72,590,1136,45,31,C.ink,true);
}
// 26. Atividade guiada no notebook, sem iniciar novo treinamento.
{
 const s=slide(26,'Notebook: transfer_learning_demo.ipynb. Piloto registrado; novo treino opcional.');
 text(s,'Hipótese antes dos resultados',72,171,1136,48,34,C.teal,true);
 text(s,'Qual estratégia se adapta mais rápido com poucos rótulos?',72,232,1136,50,29);
 text(s,'A / B / C: quais pesos aprendem?',72,331,1136,48,34,C.ink,true);
 text(s,'Uma imagem comum aos três checkpoints',72,411,1136,48,34,C.ink,true);
 text(s,'Classe real oculta → comparação → revelação',72,481,1136,50,29,C.muted);
 text(s,'Depois: conjunto de teste e custo acumulado de C',72,585,1136,48,30,C.orange,true);
}
// 27. Regra de classificação conectada ao controle do notebook.
{
 const s=slide(27,'Regra do projeto: gato = 0, cão = 1. Métricas oficiais com limiar 0,50.');
 equation(s,'p(x) = σ(wᵀh(x; θ) + b)',72,173,1136,70,43);
 equation(s,'ŷτ(x) = 1[p(x) ≥ τ]',72,279,1136,75,47);
 text(s,'Mover τ altera a decisão, com p(x) fixo',72,404,1136,52,33,C.teal,true);
 text(s,'Treinar altera θ, w e b conforme a estratégia',72,481,1136,52,31);
 text(s,'Seleção de τ: validação. Avaliação final: teste reservado.',72,581,1136,50,28,C.orange,true);
}
// 28. Native chart and native table directly from actual metrics.
{
 const s=slide(28,'Piloto exploratório em CPU, uma semente. Custo de C inclui B.');
 text(s,`${rows[0].n_test} imagens de teste, orçamento curto e sem inferência de superioridade geral`,72,153,1136,54,27,C.orange,true);
 const chart=s.charts.add('bar',{position:{left:56,top:241,width:600,height:360},title:'Acurácia de teste',titleTextStyle:{fontSize:28,fill:C.ink,bold:true},
   categories:['A · do zero','B · extração','C · ajuste'],series:[{name:'Acurácia',values:rows.map(r=>r.test_accuracy),fill:C.teal,points:[{idx:0,fill:'#64748B'},{idx:1,fill:C.teal},{idx:2,fill:C.orange}]}],
   hasLegend:false,barOptions:{direction:'column',gapWidth:120},chartFill:C.cream,plotAreaFill:C.cream,
   yAxis:{min:0,max:1,majorUnit:0.25,numberFormatCode:'0%',textStyle:{fontSize:20,fill:C.muted},majorGridlines:{fill:C.line,width:1}},
   xAxis:{textStyle:{fontSize:22,fill:C.ink},majorGridlines:null},
   dataLabels:{showValue:true,position:'outEnd',numberFormatCode:'0.0%',textStyle:{fontSize:23,fill:C.ink,bold:true}}});
 if(applyPresentationChartFont) applyPresentationChartFont(chart,{fontFamily:font});
 table(s,[['Etapa','F1 cão','Tempo\nacumulado'],...rows.map(r=>[r.experiment,r.test_f1.toFixed(3).replace('.',','),`${r.cumulative_training_seconds.toFixed(1).replace('.',',')} s`])],705,255,503,280,[110,150,243]);
 text(s,'Parâmetros treináveis',705,561,503,35,24,C.muted);
 text(s,rows.map(r=>`${r.experiment}: ${r.trainable_params.toLocaleString('pt-BR')}`).join('    '),705,604,503,32,20,C.ink);
 s.speakerNotes.text += '\n\nDADOS DA EXECUÇÃO:\n'+JSON.stringify(rows.map(r=>({experiment:r.experiment,accuracy:r.test_accuracy,f1:r.test_f1,stage_s:r.stage_training_seconds,cumulative_s:r.cumulative_training_seconds,params:r.trainable_params})),null,2)+'\nCPU: '+environment.cpu;
}
// 29. Tabelas de confusão, preservando dados reais.
{
 const s=slide(29,'Dados reais do piloto. Linhas: classe verdadeira. Colunas: classe predita.');
 for(let i=0;i<3;i++) {
  const x=72+i*390;
  text(s,`${rows[i].experiment} · ${['do zero','extração','ajuste'][i]}`,x,178,356,50,31,[C.muted,C.teal,C.orange][i],true);
  const m=rows[i].test_confusion_matrix;
  table(s,[['Real / predita','Gato','Cão'],['Gato',String(m[0][0]),String(m[0][1])],['Cão',String(m[1][0]),String(m[1][1])]],x,260,356,230,[160,98,98]);
 }
 text(s,'A prevê apenas gato. B acerta 118/128 e C acerta 121/128.',72,541,1136,50,30,C.orange,true);
 text(s,'Contagens agregadas não identificam quais exemplos mudaram',72,605,1136,40,27,C.muted);
}
// 30. Gráfico editável de custo incremental e acumulado.
{
 const s=slide(30,'Tempo de model.fit na CPU registrada. Uma medição por condição. Pré-treinamento externo excluído.');
 const chart=s.charts.add('bar',{position:{left:64,top:190,width:690,height:410},title:'Tempo local de treinamento (s)',titleTextStyle:{fontSize:28,fill:C.ink,bold:true},
  categories:['A · do zero','B · extração','C · acumulado'],
  series:[{name:'Etapa inicial',values:[rows[0].stage_training_seconds,rows[1].stage_training_seconds,rows[1].stage_training_seconds].map(v=>Number(v.toFixed(3))),fill:C.teal},{name:'Ajuste adicional',values:[0,0,Number(rows[2].stage_training_seconds.toFixed(3))],fill:C.orange}],
  hasLegend:true,barOptions:{direction:'column',grouping:'stacked',gapWidth:130},chartFill:C.cream,plotAreaFill:C.cream,
  yAxis:{min:0,max:60,majorUnit:15,textStyle:{fontSize:21,fill:C.muted},majorGridlines:{fill:C.line,width:1}},xAxis:{textStyle:{fontSize:21,fill:C.ink},majorGridlines:null},
  legend:{position:'bottom',textStyle:{fontSize:21,fill:C.ink}}});
 if(applyPresentationChartFont) applyPresentationChartFont(chart,{fontFamily:font});
 text(s,'C inclui B',810,218,398,50,34,C.orange,true);
 text(s,`${rows[1].stage_training_seconds.toFixed(1).replace('.',',')} s + ${rows[2].stage_training_seconds.toFixed(1).replace('.',',')} s\n= ${rows[2].cumulative_training_seconds.toFixed(1).replace('.',',')} s`,810,303,398,105,36);
 text(s,'Menos pesos treináveis\nnão dispensa o cálculo\nda base congelada',810,465,398,125,29,C.muted);
 text(s,'Mesmo total de parâmetros para inferência: 2.259.265',72,609,1136,36,25,C.muted);
}
// 31. Validade da evidência.
{
 const s=slide(31,'Análise metodológica do piloto. Extensões propostas, sem novos resultados.');
 text(s,'O que limita a conclusão?',72,174,1136,50,33,C.orange,true);
 text(s,'Uma semente, 128 imagens no teste e poucas épocas\nSupervisão externa e políticas distintas de BN',72,245,1136,100,31);
 text(s,'Como ampliar a evidência?',72,400,1136,50,33,C.teal,true);
 text(s,'Investigar convergência e repetir sementes\nVariar o treino com validação/teste fixos\nAvaliar um destino com maior mudança de domínio',72,475,1136,145,31);
}
// 32. Síntese acadêmica e referências para consulta.
{
 const s=slide(32);
 text(s,'Transferência define inicialização\ne restrições sobre a otimização',72,172,1136,100,40,C.teal,true);
 text(s,'A utilidade da representação depende do destino\nO piloto registra diferenças sob orçamento reduzido',72,310,1136,90,30);
 text(s,'Fundamentos e evidências',72,447,1136,38,26,C.ink,true);
 text(s,'Pan e Yang (2010), Yosinski et al. (2014), Ioffe e Szegedy (2015)\nSandler et al. (2018), Kornblith et al. (2019)',72,494,1136,70,24,C.muted);
 text(s,'Revisões: Iman et al. (2023), Zhao et al. (2024), Plested et al. (2026)\nDerivações, hipóteses e bibliografia completa no material de apoio',72,587,1136,66,23,C.muted);
}

// Exportar notas técnicas. O roteiro oral é editado em roteiro.md e deve ser preservado.
let elapsed=0;
const clock = n => `${String(Math.floor(n/60)).padStart(2,'0')}:${String(n%60).padStart(2,'0')}`;
let script='# Notas técnicas do apresentador\n\n32 slides, total planejado de **45 minutos**. Roteiro oral de ensaio em roteiro.md.\n\n';
for(let i=0;i<content.length;i++) {
 const item=content[i];
 script+=`## ${i+1}. ${item.title.replaceAll('\n',' ')} (${clock(elapsed)}–${clock(elapsed+item.seconds)})\n\n${P.slides.items[i].speakerNotes.text}\n\n`;
 elapsed+=item.seconds;
}
await fs.writeFile(path.join(ROOT,'presentation/notas_tecnicas.md'),script,'utf8');
await (await PresentationFile.exportPptx(P)).save(path.join(BUILD,'candidate.pptx'));
for(let i=0;i<P.slides.items.length;i++) {
 const slide=P.slides.items[i];
 const blob=await P.export({slide,format:'png',scale:1});
 await fs.writeFile(path.join(BUILD,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await blob.arrayBuffer()));
 const layout=await slide.export({format:'layout'});
 await fs.writeFile(path.join(BUILD,`slide-${String(i+1).padStart(2,'0')}.layout.json`),await layout.text());
}
const finalPath=path.resolve(process.env.FINAL_PPTX || path.join(ROOT,'presentation/slides.pptx'));
await fs.mkdir(path.dirname(finalPath),{recursive:true});
const result=await finalizePresentation({
 workspaceDir:ROOT,candidatePath:path.join(BUILD,'candidate.pptx'),finalPath,
 explicitTotalSlideCount:32,requiredNativeChartOwnerSlides:[28,30],requiredNativeTableOwnerSlides:[20,21,28,29],
 materializeLiteralChartWorkbooks:true,
 pythonExecutable:process.env.RUNTIME_PYTHON,
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),
 layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit',
  '--require-native-table-slide','20','--require-native-table-slide','21','--require-native-table-slide','28','--require-native-table-slide','29'],
 fontPolicy:{basis:'design',families:[font,'Cambria Math']},verifyArtifactToolImport:true,
 receiptPath:path.join(BUILD,path.basename(path.dirname(finalPath))+'-'+path.basename(finalPath)+'.validation.json')
});
console.log(JSON.stringify({finalPath,result},null,2));
