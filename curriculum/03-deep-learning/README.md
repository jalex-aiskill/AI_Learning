# Fase 3 — Deep Learning

## Objetivos

- Entender redes neurais fundamentais e o processo de treinamento.
- Escolher arquiteturas adequadas para visão computacional e NLP.

## Tópicos

- Perceptrons e MLPs
- Backpropagation
- SGD, Adam e regularização
- CNNs
- RNNs e LSTMs
- Transformers
- Transfer learning e fine-tuning

## Estudos por tema

- [Teste e avaliação de redes neurais](teste-modelos/README.md)
- [PyTorch, TensorFlow e Keras](frameworks/README.md)

## Exercícios e notas

| Item | Status | Evidência |
|---|---|---|
| Redes neurais fundamentais | Não iniciado | |
| CNN para visão | Não iniciado | |
| RNN/LSTM | Não iniciado | |
| Transformers | Não iniciado | |

## Critério de conclusão

Implementar uma rede neural do zero em pelo menos um modelo aplicado a visão ou texto.

## Exercícios progressivos

| Exercício | Nível | Resultado esperado |
|---|---|---|
| Implementar um perceptron ou MLP com PyTorch | 1 | Forward pass, loss e atualização |
| Comparar PyTorch, Keras e TensorFlow em um dataset pequeno | 2 | Mesma avaliação e análise das diferenças |
| Treinar uma CNN ou modelo textual com checkpoints e TensorBoard | 3 | Curvas, modelo salvo, teste e análise de erros |

## Resumo de revisão

- TensorFlow/Keras são adequados para prototipagem estruturada; PyTorch oferece controle explícito para experimentação.
- Backpropagation calcula gradientes para atualizar parâmetros.
- Otimizadores controlam a atualização, mas regularização e dados continuam determinantes.
- CNNs exploram padrões espaciais; transformers usam atenção para relações entre tokens.
