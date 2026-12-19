# Resumo — RAG

## Ideia principal

RAG recupera documentos relevantes e fornece seu conteúdo ao modelo no momento da geração.

## Conceitos essenciais

- **Chunking:** divisão dos documentos em unidades recuperáveis.
- **Embedding:** representação vetorial de significado.
- **Retriever:** componente que localiza conteúdo relevante.
- **Reranking:** reordena candidatos recuperados.
- **Groundedness:** relação entre a resposta e as fontes fornecidas.

## Fluxo

Ingerir documentos, criar chunks e embeddings, indexar, recuperar contextos relevantes, gerar uma resposta e citar as fontes.

## Erros comuns

- Chunks grandes demais ou sem contexto.
- Avaliar apenas a resposta final, ignorando a recuperação.
- Usar documentos ambíguos sem metadados.
- Permitir respostas sem indicar a falta de evidência.
