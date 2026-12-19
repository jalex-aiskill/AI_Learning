# Resumo — PyTorch, TensorFlow e Keras

## Ideia principal

PyTorch oferece execução dinâmica e controle explícito; TensorFlow fornece a plataforma e o ecossistema; Keras fornece uma API de alto nível sobre TensorFlow.

## Comparação rápida

- **PyTorch:** tensores, `Dataset`, `DataLoader`, loops de treino explícitos.
- **TensorFlow:** execução distribuível, TensorFlow Datasets e ecossistema completo.
- **Keras:** construção rápida com `Sequential`, `Model`, callbacks e `fit`.

## Conceitos comuns

- Tensores e dispositivos
- Funcões de perda
- Otimizadores
- Datasets e batching
- Checkpoints
- Avaliação fora do loop de treino

## Revisão prática

1. Mover dados e modelo para o dispositivo.
2. Gerar batches.
3. Calcular previsão e loss.
4. Calcular ou obter gradientes.
5. Atualizar parâmetros.
6. Avaliar sem alterar pesos.
