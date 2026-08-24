from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
ADMIN_UPLOAD_DIR = DATA_DIR / "uploads" / "admin"
CLIENT_UPLOAD_DIR = DATA_DIR / "uploads" / "client"
BENCHMARK_DIR = DATA_DIR / "benchmarks"

def create_required_directories():
    for directory in [ADMIN_UPLOAD_DIR, CLIENT_UPLOAD_DIR, BENCHMARK_DIR]:
        directory.mkdir(parents=True, exist_ok=True)
