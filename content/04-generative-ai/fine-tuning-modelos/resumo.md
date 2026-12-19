# Resumo — Fine-tuning de modelos

## Ideia principal

Fine-tuning adapta o comportamento de um modelo usando dados específicos, mas não substitui dados limpos ou avaliação.

## Conceitos essenciais

- **Full fine-tuning:** altera todos os pesos aplicáveis.
- **LoRA:** treina adaptações pequenas nos pesos existentes.
- **QLoRA:** combina quantização da base com treino de adaptações.
- **Catastrophic forgetting:** o modelo perde capacidades anteriores ao treinar em dados estreitos.
- **Baseline:** comparação com o modelo original e com prompting.

## Quando usar

Use fine-tuning para padrões estáveis e repetíveis que justificam adaptação. Prefira RAG ou prompting quando a necessidade principal é fornecer conhecimento atualizado ou fontes externas.
