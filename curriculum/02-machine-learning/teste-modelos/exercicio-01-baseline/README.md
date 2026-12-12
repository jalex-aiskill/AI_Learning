# Exercício 1 — Baseline de classificação

Compara uma previsão ingênua com regressão logística e árvore de decisão no dataset Wisconsin Breast Cancer Diagnostic, embutido no scikit-learn. Não é necessário baixar um arquivo de dados.

## Requisitos

- Python 3.10+
- scikit-learn instalado a partir de `requirements.txt`

## Executar

Na pasta `curriculum/02-machine-learning/teste-modelos`:

```bash
python -m pip install -r exercicio-01-baseline/requirements.txt
python exercicio-01-baseline/main.py
```

Para criar e ativar um ambiente virtual, consulte os comandos Linux/macOS ou Windows PowerShell em [exercicios.md](../exercicios.md#executar).

## O que observar

- A baseline `DummyClassifier` sempre prevê a classe mais comum.
- A classe positiva é maligno. Por isso, recall mede quantos dos casos malignos o modelo encontrou.
- A regressão logística usa `StandardScaler` dentro de um pipeline; a árvore não precisa de padronização.
- ROC-AUC usa as probabilidades previstas. As matrizes aparecem na ordem `[[TN, FP], [FN, TP]]`.

Registre os resultados no [resumo do tema](../resumo.md). O dataset e as métricas são para aprendizagem, não para diagnóstico clínico.
