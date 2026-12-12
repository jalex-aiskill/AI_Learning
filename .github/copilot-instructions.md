# Copilot Instructions

## Repository overview

Este repositório é um plano pessoal de estudos para a carreira de AI Engineer. Ele usa Markdown para organizar uma trilha progressiva e projetos práticos em Python e IA.

Os principais pontos de entrada são:

- `indice.md`: visão geral da trilha original
- `README.md`: navegação e propósito do repositório
- `curriculum/`: fases detalhadas da trilha
- `projects/`: projetos práticos e seus artefatos

Dentro de `curriculum/`, cada tema específico pode ter uma subpasta própria com um `README.md`. Exemplos existentes incluem `teste-modelos`, `fine-tuning-modelos`, `rag` e `local-ai`.

## Build, test, and lint

Atualmente não existe build system, gerenciador de dependências, suite de testes ou configuração de lint.

Ao adicionar código ou projetos, use a ferramenta apropriada ao projeto e documente os comandos no README do projeto. Não assuma um framework ou gerenciador até que exista um manifest.

Para mudanças em Markdown:

```sh
git --no-pager diff --check
git --no-pager diff
```

## Content architecture

A trilha é organizada em cinco fases crescentes:

1. Fundamentos
2. Machine Learning
3. Deep Learning
4. IA Generativa e LLMs
5. MLOps e Portfólio

Cada fase está em `curriculum/NN-nome/README.md` e deve explicitar objetivos, tópicos, progresso e critérios de conclusão.

## Repository conventions

- Preserve o idioma português dos documentos existentes.
- Use nomes de diretórios com prefixo numérico para representar a ordem da trilha.
- Mantenha `indice.md` como índice enxuto e use os READMEs das fases para o conteúdo detalhado.
- Use tabelas para status, recursos e métricas; use listas para objetivos e tópicos.
- Ao registrar projetos em `projects/`, documente problema, dados, baseline, métricas, limitações, execução e próximos passos.
- Os exercícios devem usar os modelos progressivos de `templates/exercicio.md` e `templates/resumo.md`.
- Ao adicionar práticas para TensorFlow, PyTorch, Keras, LangChain, CrewAI, RAG ou IA local, separar implementação mínima, integração e sistema completo.
