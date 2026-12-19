"""Compare simple classification baselines on scikit-learn's breast-cancer data."""

from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


RANDOM_STATE = 42
TEST_SIZE = 0.2


def main() -> None:
    dataset = load_breast_cancer()
    features = dataset.data

    # In scikit-learn's dataset, 0 is malignant and 1 is benign.
    # Map malignant to 1 so recall/precision describe malignant cases.
    target = (dataset.target == 0).astype(int)

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=target,
    )

    models = {
        "Dummy (classe mais comum)": DummyClassifier(strategy="most_frequent"),
        "Regressão logística": make_pipeline(
            StandardScaler(),
            LogisticRegression(max_iter=2_000, random_state=RANDOM_STATE),
        ),
        "Árvore de decisão": DecisionTreeClassifier(
            max_depth=3,
            random_state=RANDOM_STATE,
        ),
    }

    print("Dataset: Wisconsin Breast Cancer Diagnostic (scikit-learn)")
    print(f"Observações: {len(features)} | Features: {features.shape[1]}")
    print(f"Treino: {len(x_train)} | Teste: {len(x_test)}")
    print("Classe positiva (1): maligno")
    print()
    print(f"{'Modelo':<28} {'Accuracy':>9} {'Precision':>10} {'Recall':>9} {'F1':>8} {'ROC-AUC':>9}")
    print("-" * 78)

    for name, model in models.items():
        model.fit(x_train, y_train)
        predictions = model.predict(x_test)

        scores = (
            accuracy_score(y_test, predictions),
            precision_score(y_test, predictions, zero_division=0),
            recall_score(y_test, predictions, zero_division=0),
            f1_score(y_test, predictions, zero_division=0),
        )

        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(x_test)[:, 1]
            roc_auc = roc_auc_score(y_test, probabilities)
        else:
            roc_auc = float("nan")

        print(
            f"{name:<28} {scores[0]:>9.3f} {scores[1]:>10.3f} "
            f"{scores[2]:>9.3f} {scores[3]:>8.3f} {roc_auc:>9.3f}"
        )
        print("  Matriz de confusão [[TN, FP], [FN, TP]]:")
        print(confusion_matrix(y_test, predictions, labels=[0, 1]))

    print()
    print("Nota: métricas são para fins didáticos; não usar para diagnóstico clínico.")


if __name__ == "__main__":
    main()
