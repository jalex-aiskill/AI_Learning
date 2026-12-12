# Exercícios — Teste e avaliação de modelos

## Exercício 1 — Baseline

**Nível:** 1

Use o dataset **Wisconsin Breast Cancer Diagnostic**, disponibilizado pelo scikit-learn sem download manual. Tem 569 observações, 30 atributos numéricos e duas classes: benigno e maligno.

Na primeira execução, compare:

- `DummyClassifier` (`most_frequent`): referência ingênua que sempre prevê a classe mais comum.
- Regressão logística: modelo linear com features padronizadas.
- Árvore de decisão: modelo não linear simples.

O código separa treino e teste de forma estratificada e relata accuracy, precision, recall, F1 e ROC-AUC. A classe positiva é **maligno**, para que o recall indique a proporção de casos malignos encontrados.

### Executar

Requer Python 3.10 ou superior.

Linux/macOS:

```bash
cd curriculum/02-machine-learning/teste-modelos
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r exercicio-01-baseline/requirements.txt
python exercicio-01-baseline/main.py
```

Windows PowerShell:

```powershell
cd curriculum/02-machine-learning/teste-modelos
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r exercicio-01-baseline/requirements.txt
python exercicio-01-baseline/main.py
```

### Tarefas

1. Execute o código sem alterar nada e anote as métricas.
2. Compare o recall da classe maligna entre os modelos.
3. Explique por que a baseline ingênua pode obter accuracy razoável e ainda assim falhar no objetivo.
4. Mude `test_size` de `0.2` para `0.3`. O que muda? A comparação continua justa?
5. Altere `max_depth` da árvore para `2` e depois para `None`. Observe a diferença entre complexidade e desempenho.

**Entrega:** código executado, tabela de métricas, matrizes de confusão e respostas às tarefas. As métricas são para aprendizagem, não para uso clínico.

## Exercício 2 — Pipeline sem vazamento

**Nível:** 2

Crie um pipeline com imputação, codificação e validação cruzada.

**Entrega:** código reprodutível, curva ou comparação de folds e justificativa da métrica.

## Exercício 3 — Análise de modelo

**Nível:** 3

Compare pelo menos três modelos em dois datasets ou problemas diferentes. Analise métricas, matrizes de confusão e casos incorretos.

**Entrega:** relatório, modelo final salvo, script de execução e recomendação fundamentada.
