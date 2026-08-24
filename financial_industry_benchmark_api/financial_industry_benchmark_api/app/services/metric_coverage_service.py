from app.core.constants import MIN_METRIC_COVERAGE

class MetricCoverageService:
    def calculate_coverage(self, metrics, metric_config):
        expected = list(metric_config.keys())
        available = [m for m in expected if metrics.get(m) is not None]
        missing = [m for m in expected if m not in available]
        pct = (len(available) / len(expected) * 100) if expected else 0
        return {"expected_count": len(expected), "available_count": len(available),
                "missing_count": len(missing), "coverage_percentage": round(pct, 2),
                "available_metrics": available, "missing_metrics": missing}

    def validate_minimum_coverage(self, coverage, minimum_coverage=MIN_METRIC_COVERAGE):
        if coverage["coverage_percentage"] < minimum_coverage:
            raise ValueError(f"Insufficient metric coverage: {coverage['coverage_percentage']}%. Required: {minimum_coverage}%.")
