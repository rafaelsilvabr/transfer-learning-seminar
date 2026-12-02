# Licenças e atribuições

O código e a documentação autorais deste projeto usam a licença MIT. Essa licença
não altera os direitos sobre dados, pesos e publicações de terceiros.

- **Cats vs. Dogs**: fotografias oriundas da coleção de Microsoft Research/Asirra.
  Usamos a versão filtrada distribuída no tutorial oficial do TensorFlow.
  Consulte os termos da fonte antes de redistribuir ou empregar as imagens fora
  deste experimento acadêmico. Não publicamos fotografias ou o ZIP no repositório.
  [Tutorial e fonte](https://www.tensorflow.org/tutorials/images/transfer_learning).
  [Página original Microsoft](https://www.microsoft.com/en-us/download/details.aspx?id=54765).
- **ImageNet**: os pesos foram aprendidos nesse dataset. Os termos de acesso às
  imagens do ImageNet não equivalem à licença do código deste projeto.
  [ImageNet](https://www.image-net.org/).
- **TensorFlow e Keras**: implementações externas sob Apache 2.0.
  O projeto chama suas APIs e não inclui cópias de pesos ou do código das bibliotecas.
  [Keras Applications](https://keras.io/api/applications/).
- **Artigos**: referências e DOIs aparecem em `presentation/references.bib`.
  Diagramas e slides são autorais. Não reproduzimos figuras dos artigos.
- **Ilustrações didáticas**: `presentation/assets/` contém imagens geradas para
  a apresentação pela ferramenta integrada. Elas não foram extraídas do dataset,
  dos artigos ou do ImageNet e não representam resultados do modelo. A aparência
  térmica é simulada. Prompts e usos estão documentados junto aos arquivos.

Os pesos são baixados pela distribuição oficial do Keras e permanecem em `data/keras/`,
fora do controle de versão. As métricas e os gráficos deste repositório representam
somente as execuções identificadas em seus metadados.
