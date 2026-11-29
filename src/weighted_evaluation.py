def validate_weights(weights):
    if not weights:
        raise ValueError("Weights cannot be empty")

    if any(weight < 0 for weight in weights.values()):
        raise ValueError("Weights cannot be negative")

    if not abs(sum(weights.values()) - 1.0) < 1e-9:
        raise ValueError("Weights must sum to 1")


def calculate_differences(baseline_metrics, candidate_metrics, weights):
    differences = {}

    for metric in weights:
        if metric not in baseline_metrics or metric not in candidate_metrics:
            raise KeyError(f"Missing metric: {metric}")

        differences[metric] = (
            candidate_metrics[metric] - baseline_metrics[metric]
        )

    return differences


def calculate_weighted_score(differences, weights):
    validate_weights(weights)

    score = 0

    for metric, weight in weights.items():
        if metric not in differences:
            raise KeyError(f"Missing difference: {metric}")

        score += weight * differences[metric]

    return score


def evaluate_candidate(baseline_metrics, candidate_metrics, weights):
    validate_weights(weights)

    differences = calculate_differences(
        baseline_metrics,
        candidate_metrics,
        weights
    )

    score = calculate_weighted_score(differences, weights)

    return {
        "differences": differences,
        "weighted_score": score
    }