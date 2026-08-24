from app.services.analysis_service import AnalysisService
from app.services.benchmark_version_service import BenchmarkVersionService
from app.services.safe_scoring_engine import SafeScoringEngine
from app.services.metric_coverage_service import MetricCoverageService
from app.services.comparison_service import ComparisonService
from app.config import BENCHMARK_DIR
from app.industry_configs.default_financial import DEFAULT_FINANCIAL_METRICS

class ClientService:
    def __init__(self):
        self.analysis = AnalysisService()
        self.versioning = BenchmarkVersionService(BENCHMARK_DIR)
        self.scoring = SafeScoringEngine()
        self.coverage = MetricCoverageService()
        self.comparison = ComparisonService()

    def analyze_client_company(self, industry_name, file_path, requested_year=None):
        result = self.analysis.analyze_workbook(file_path, requested_year)
        metrics = result["calculated_metrics"]
        coverage = self.coverage.calculate_coverage(metrics, DEFAULT_FINANCIAL_METRICS)
        self.coverage.validate_minimum_coverage(coverage)
        benchmark_data = self.versioning.load_latest(industry_name)
        benchmark_metrics = benchmark_data["benchmark_metrics"]
        scores, details = {}, []
        for metric, config in DEFAULT_FINANCIAL_METRICS.items():
            company_value = metrics.get(metric)
            info = benchmark_metrics.get(metric)
            benchmark_value = info.get("benchmark_value") if info else None
            score = self.scoring.calculate_metric_score(company_value, benchmark_value, config["direction"])
            scores[metric] = score
            if company_value is not None and benchmark_value is not None:
                details.append({"metric_name": config["name"], "company_value": company_value,
                                "industry_benchmark": benchmark_value, "score": score,
                                "direction": config["direction"]})
        final_score = self.scoring.calculate_final_score(scores, DEFAULT_FINANCIAL_METRICS)
        if final_score is None: raise ValueError("No comparable metrics available for scoring.")
        return {"industry_name": industry_name, "benchmark_version": benchmark_data["version"],
                "selected_year": result["selected_year"], "analysis_method": result["analysis_method"],
                "company_score": final_score, "industry_standard_score": 100.0,
                "comparison": self.comparison.compare_scores(final_score, 100.0),
                "metric_scores": scores, "metric_details": details, "metric_coverage": coverage,
                "warnings": result["warnings"]}
