from app.services.analysis_service import AnalysisService
from app.services.robust_benchmark_service import RobustBenchmarkService
from app.services.benchmark_version_service import BenchmarkVersionService
from app.config import BENCHMARK_DIR

class AdminService:
    def __init__(self):
        self.analysis = AnalysisService()
        self.benchmark = RobustBenchmarkService()
        self.versioning = BenchmarkVersionService(BENCHMARK_DIR)

    def process_industry_files(self, industry_name, file_paths, requested_year=None):
        success, failed, metrics = [], [], []
        for path in file_paths:
            try:
                result = self.analysis.analyze_workbook(path, requested_year)
                metrics.append(result["calculated_metrics"])
                success.append({"file_path": path, "warnings": result["warnings"]})
            except Exception as exc:
                failed.append({"file_path": path, "error": str(exc)})
        if not metrics: raise ValueError("None of the uploaded files could be analyzed.")
        benchmark_metrics = self.benchmark.create_benchmark(metrics)
        version = self.versioning.save_new_version(industry_name, benchmark_metrics)
        return {"industry_name": industry_name, "total_files_received": len(file_paths),
                "successful_files": len(success), "failed_files": len(failed),
                "benchmark_version": version, "benchmark_metrics": benchmark_metrics,
                "successful_file_details": success, "failed_file_details": failed}
