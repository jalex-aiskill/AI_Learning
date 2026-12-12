# Resumo — IA local

## Ideia principal

IA local permite privacidade e controle, mas exige equilibrar tamanho do modelo, quantização, contexto e hardware.

## Conceitos essenciais

- **Quantização:** redução da precisão dos pesos para economizar memória.
- **GGUF:** formato usado por runtimes como llama.cpp.
- **Context window:** quantidade máxima de texto considerada em uma execução.
- **VRAM:** memória da GPU disponível para pesos e contexto.
- **Latência:** tempo até gerar uma resposta.

## Diretrizes para este PC

Comece com modelos 7-8B quantizados, contexto moderado e batch pequeno. Registre VRAM, uso de RAM e temperatura. Aumente capacidade apenas após medir qualidade e desempenho.
