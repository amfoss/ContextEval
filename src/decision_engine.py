def check_constraints(candidate_metrics, requirements):
    results = {}

    for metric, threshold in requirements.items():
        actual_value = candidate_metrics[metric]

        if actual_value >= threshold:
            results[metric] = "PASS"
        else:
            results[metric] = "FAIL"

    return results


def check_recall_uncertainty(lower, upper, threshold):

    if lower >= threshold:
        return "PASS"

    elif upper < threshold:
        return "FAIL"

    else:
        return "UNCERTAIN"


def make_decision(candidate_metrics, requirements, recall_ci):

    recall_threshold = requirements["recall_malignant"]
    lower, upper = recall_ci

    if not (0 <= lower <= upper <= 1):
        raise ValueError("Invalid confidence interval")

    # Check all hard constraints except recall.
    other_requirements = {
        metric: threshold
        for metric, threshold in requirements.items()
        if metric != "recall_malignant"
    }

    constraint_results = check_constraints(
        candidate_metrics,
        other_requirements
    )

    failed_constraints = [
        metric for metric, status in constraint_results.items()
        if status == "FAIL"
    ]

    if failed_constraints:
        return {
            "decision": "REJECT",
            "reason": "One or more hard constraints failed",
            "constraint_results": constraint_results
        }

    # Evaluate recall using its confidence interval.
    recall_result = check_recall_uncertainty(
        lower, upper, recall_threshold
    )

    if recall_result == "FAIL":
        decision = "REJECT"

    elif recall_result == "UNCERTAIN":
        decision = "DEFER"

    else:
        decision = "ACCEPT"

    constraint_results["recall_malignant"] = recall_result

    return {
        "decision": decision,
        "reason": "Decision based on constraints and recall uncertainty",
        "constraint_results": constraint_results
    }
def make_full_decision(
    baseline_metrics,
    candidate_metrics,
    requirements,
    recall_ci,
    weights
):
    from src.weighted_evaluation import evaluate_candidate

    weighted_result = evaluate_candidate(
        baseline_metrics,
        candidate_metrics,
        weights
    )

    decision_result = make_decision(
        candidate_metrics,
        requirements,
        recall_ci
    )

    decision_result["weighted_score"] = weighted_result["weighted_score"]
    decision_result["metric_differences"] = weighted_result["differences"]

    return decision_result