# Resumo — Teste e avaliação de modelos

## Ideia principal

Avaliação deve medir o desempenho em dados não vistos e refletir o custo real da tarefa.

## Conceitos essenciais

- **Baseline:** referência simples que todo modelo deve superar.
- **Validação cruzada:** estimativa robusta usando vários cortes dos dados.
- **Métrica:** medida ligada ao objetivo, não apenas à accuracy.
- **Vazamento:** uso indevido de informação do conjunto de teste durante treino ou pré-processamento.

## Fluxo de avaliação

Separar treino e teste, preparar dados dentro do pipeline, ajustar hiperparâmetros por validação, treinar no conjunto completo de treino e avaliar uma única vez no teste.

## Erros comuns

- Ajustar pré-processamento antes da divisão dos dados.
- Escolher o melhor modelo olhando várias vezes o teste.
- Usar accuracy em classes desbalanceadas sem contexto.
- Comparar resultados obtidos em splits diferentes.
