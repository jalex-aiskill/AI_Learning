"""Evaluate logistic regression with repeated random holdout splits."""

from statistics import mean, stdev

from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


RANDOM_STATE = 42
TEST_SIZE = 0.2
REPETITIONS = 5


def make_model():
    return make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=2_000, random_state=RANDOM_STATE),
    )


def main() -> None:
    dataset = load_breast_cancer()
    features = dataset.data

    # In scikit-learn's dataset, 0 is malignant and 1 is benign.
    # Map malignant to 1 so recall describes malignant cases.
    target = (dataset.target == 0).astype(int)

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=target,
    )

    recalls = []
    print("Repeated holdout na parte de treino:")

    for seed in range(REPETITIONS):
        x_subtrain, x_val, y_subtrain, y_val = train_test_split(
            x_train,
            y_train,
            test_size=TEST_SIZE,
            random_state=seed,
            stratify=y_train,
        )

        model = make_model()
        model.fit(x_subtrain, y_subtrain)
        predictions = model.predict(x_val)
        recall = recall_score(y_val, predictions, pos_label=1)
        recalls.append(recall)
        print(f"  Divisão {seed + 1}: recall maligno = {recall:.3f}")

    print(f"\nRecall médio nas {REPETITIONS} divisões: {mean(recalls):.3f}")
    print(f"Desvio-padrão: {stdev(recalls):.3f}")

    final_model = make_model()
    final_model.fit(x_train, y_train)
    test_predictions = final_model.predict(x_test)
    final_recall = recall_score(y_test, test_predictions, pos_label=1)

    print("\nAvaliação final no conjunto de teste reservado:")
    print(f"Recall maligno: {final_recall:.3f}")
    print("Matriz de confusão [[TN, FP], [FN, TP]]:")
    print(confusion_matrix(y_test, test_predictions, labels=[0, 1]))
    print("\nNota: resultados didáticos; não usar para diagnóstico clínico.")


if __name__ == "__main__":
    main()
