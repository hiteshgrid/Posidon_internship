from datetime import datetime, timezone
from pathlib import Path
import json

class BenchmarkVersionService:
    def __init__(self, benchmark_directory):
        self.benchmark_directory = Path(benchmark_directory)

    def _dir(self, industry):
        path = self.benchmark_directory / industry.strip().lower().replace(" ", "_")
        path.mkdir(parents=True, exist_ok=True)
        return path

    def save_new_version(self, industry, benchmark_metrics):
        directory = self._dir(industry)
        versions = sorted(directory.glob("version_*.json"))
        version = len(versions) + 1
        data = {"industry_name": industry, "version": version,
                "created_at": datetime.now(timezone.utc).isoformat(),
                "benchmark_metrics": benchmark_metrics}
        path = directory / f"version_{version}.json"
        path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        (directory / "latest.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
        return {"version": version, "path": str(path)}

    def load_latest(self, industry):
        path = self._dir(industry) / "latest.json"
        if not path.exists(): raise FileNotFoundError(f"No benchmark exists for industry: {industry}")
        return json.loads(path.read_text(encoding="utf-8"))
