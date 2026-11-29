from sklearn.metrics import (
    accuracy_score,
    recall_score,
    precision_score,
    roc_auc_score
)

MALIGNANT = 0


def get_metrics(model, X, y):
    """
    Calculate evaluation metrics for a classification model.
    """

    predictions = model.predict(X)

    malignant_probabilities = model.predict_proba(X)[:, 0]

    metrics = {
        "accuracy": accuracy_score(y, predictions),

        "recall_malignant": recall_score(
            y, predictions, pos_label=MALIGNANT
        ),

        "precision_malignant": precision_score(
            y, predictions, pos_label=MALIGNANT
        ),

        "auc": roc_auc_score(
            y == MALIGNANT, malignant_probabilities
        )
    }

    return metrics