# Resumo — Teste e avaliação de redes neurais

## Ideia principal

Redes neurais devem ser avaliadas pelo comportamento em dados não vistos e pelas curvas de treinamento.

## Conceitos essenciais

- **Loss:** mede a diferença entre a previsão e o alvo.
- **Gradiente:** direção usada para atualizar parâmetros.
- **Otimizador:** algoritmo que aplica atualizações.
- **Regularização:** limita complexidade ou dependência excessiva em parâmetros.
- **Early stopping:** interrompe o treino quando a validação deixa de melhorar.

## Diagnóstico rápido

- Loss de treino alta e validação alta: underfitting.
- Loss de treino baixa e validação alta: overfitting.
- Curvas instáveis: learning rate, batch, dados ou normalização precisam revisão.
