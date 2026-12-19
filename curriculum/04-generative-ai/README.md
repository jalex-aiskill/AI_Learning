# Fase 4 — IA Generativa e LLMs

## Objetivos

- Entender a arquitetura e o ciclo de desenvolvimento de aplicações com LLMs.
- Aplicar técnicas modernas de adaptação e geração controlada.

## Tópicos

- Fundamentos de modelos de linguagem
- Tokenização e embeddings
- Prompting e avaliação
- RAG
- Fine-tuning
- Agentes e tool calling
- Diffusion models
- Segurança e mitigação de alucinações
- Fine-tuning de modelos
- RAG
- IA local

## Estudos por tema

- [Fine-tuning de modelos](fine-tuning-modelos/README.md)
- [RAG](rag/README.md)
- [IA local](local-ai/README.md)
- [LangChain e sistemas multiagente](langchain-crewai/README.md)

## Exercícios e notas

| Item | Status | Evidência |
|---|---|---|
| Embeddings e busca semântica | Não iniciado | |
| RAG | Não iniciado | |
| Avaliação de LLM | Não iniciado | |
| Fine-tuning ou adaptação | Não iniciado | |

## Critério de conclusão

Construir uma aplicação com LLM que tenha entrada, recuperação ou contexto, geração e avaliação mensurável.

## Exercícios progressivos

| Exercício | Nível | Resultado esperado |
|---|---|---|
| Gerar embeddings e executar uma busca por similaridade | 1 | Ranking correto em uma coleção pequena |
| Construir RAG local com documentos próprios | 2 | Recuperação, resposta citada e avaliação |
| Adaptar um modelo pequeno ou criar um agente com ferramentas | 3 | Configuração reproduzível, métricas e limites documentados |

## Resumo de revisão

- RAG combina recuperação com geração e reduz dependência exclusiva da memória do modelo.
- Fine-tuning altera pesos; prompting e RAG alteram principalmente contexto ou instruções.
- IA local exige equilibrar qualidade, memória, latência e privacidade.
- Agentes precisam de ferramentas, controle de estado, limites e avaliação de tarefas.
