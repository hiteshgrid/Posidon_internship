from app.services.robust_benchmark_service import RobustBenchmarkService

def test_benchmark():
    result = RobustBenchmarkService().create_benchmark([
        {"roe": 0.10}, {"roe": 0.20}, {"roe": 0.15}
    ])
    assert result["roe"]["benchmark_value"] == 0.15
