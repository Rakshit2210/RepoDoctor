"""Repository health scoring."""

from repodoctor.checks import CheckResult


def calculate_score(results: list[CheckResult]) -> int:
    """Calculate a normalized health score from 0 to 100."""

    total_weight = sum(result.weight for result in results)

    if total_weight == 0:
        return 0

    earned_weight = sum(
        result.weight
        for result in results
        if result.passed
    )

    return round((earned_weight / total_weight) * 100)


def get_grade(score: int) -> str:
    """Return a descriptive grade for a health score."""

    if score >= 90:
        return "Excellent"

    if score >= 75:
        return "Good"

    if score >= 50:
        return "Fair"

    return "Needs Improvement"