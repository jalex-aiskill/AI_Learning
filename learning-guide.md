# Guia de estudos prático

Este repositório combina teoria, implementação e revisão ativa. O objetivo não é apenas concluir exercícios, mas conseguir explicar decisões, reproduzir resultados e transformar conhecimento em projetos.

## Ciclo recomendado

Cada capítulo deve seguir este ciclo:

1. Ler o tópico e escrever um resumo curto antes da prática.
2. Resolver o exercício de nível 1.
3. Aumentar a dificuldade em um exercício de nível 2 ou 3.
4. Corrigir erros e completar o resumo de revisão.
5. Repetir a revisão após 1 dia, 7 dias e 30 dias.

## Níveis dos exercícios

| Nível | Objetivo | Exemplo |
|---|---|---|
| 1 — Conceito | Implementar uma versão mínima | Tensor básico, baseline ou chamada simples |
| 2 — Integração | Combinar componentes | Pipeline com validação e métricas |
| 3 — Sistema | Resolver um problema completo | API, dados, avaliação e monitoramento |

## Estrutura de cada tema

Cada tema deve conter:

- `exercicios.md`: exercícios progressivos e critérios de conclusão
- `resumo.md`: resumo curto para revisão
- `notebooks/` ou `src/`: implementações práticas, quando aplicável
- `results/`: métricas, comparações e artefatos

## Ambiente recomendado

Com RTX 3060 de 12 GB e 16 GB de RAM, priorize:

- PyTorch com CUDA para treino e experimentação.
- TensorFlow/Keras apenas em estudos específicos, evitando manter ambos como dependência principal.
- Ollama, llama.cpp ou modelos GGUF quantizados para IA local.
- Modelos de até cerca de 7-8B com quantização inicialmente; dimensionar lote e contexto antes de modelos maiores.
- Google Colab gratuito ou Kaggle para treino mais pesado ou testes de GPUs diferentes.
- Hugging Face para datasets, modelos, documentações e experimentos gratuitos.

Não tente maximizar batch size ou contexto. Comece pequeno, registre uso de VRAM e compare qualidade, latência e memória.

## Ferramentas gratuitas

- Python, VS Code, Jupyter e Git.
- Docker quando houver necessidade de ambientes reproduzíveis.
- Hugging Face Datasets, Transformers e Spaces.
- Kaggle e Google Colab para notebooks gratuitos.
- Ollama ou llama.cpp para modelos locais.
- LangSmith pode ser usado em nível gratuito quando disponível, mas não deve ser requisito obrigatório.
- CrewAI ou LangGraph podem ser experimentados em testes pequenos com APIs gratuitas ou modelos locais.

Cada projeto deve registrar licenças, limites de API e alternativas locais.
