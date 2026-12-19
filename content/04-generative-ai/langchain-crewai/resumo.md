# Resumo — LangChain e sistemas multiagente

## Ideia principal

LangChain facilita componentes de aplicações com LLM. LangGraph controla workflows com estado. CrewAI organiza agentes especializados e tarefas.

## Conceitos essenciais

- **Prompt:** instruções e contexto enviados ao modelo.
- **Chain:** sequência composta de componentes.
- **Tool:** função externa que o modelo pode solicitar.
- **Memory ou estado:** informação mantida entre etapas.
- **Retriever:** componente que fornece contexto relevante.
- **Tracing:** registro dos passos e decisões da aplicação.

## Quando usar vários agentes

Use vários agentes quando houver separação clara de responsabilidades e coordenação mensurável. Para tarefas simples, uma chain ou uma única chamada é mais fácil de testar e manter.

## Controles necessários

- Limite de passos
- Lista de ferramentas permitidas
- Validação de saída
- Timeout e fallback
- Registro de custo e latência
