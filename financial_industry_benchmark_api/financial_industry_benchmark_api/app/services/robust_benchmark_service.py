from statistics import mean, median
from app.core.exceptions import BenchmarkError

class RobustBenchmarkService:
    def _valid(self, values):
        result = []
        for value in values:
            try:
                number = float(value)
                if number == number and number not in (float("inf"), float("-inf")): result.append(number)
            except (ValueError, TypeError): pass
        return result

    def _filter_outliers(self, values):
        if len(values) < 4: return values
        s = sorted(values)
        q1, q3 = s[len(s)//4], s[(3*len(s))//4]
        iqr = q3 - q1
        if iqr == 0: return values
        filtered = [v for v in values if q1 - 1.5*iqr <= v <= q3 + 1.5*iqr]
        return filtered or values

    def create_benchmark(self, company_metrics):
        if not company_metrics: raise BenchmarkError("No company metrics available.")
        result = {}
        for metric in set().union(*(x.keys() for x in company_metrics)):
            raw = self._valid([x.get(metric) for x in company_metrics])
            if not raw:
                result[metric] = None
                continue
            filtered = self._filter_outliers(raw)
            benchmark = median(filtered) if len(filtered) < 5 else mean(filtered)
            result[metric] = {"benchmark_value": round(benchmark, 6), "mean": round(mean(filtered), 6),
                              "median": round(median(filtered), 6), "raw_sample_count": len(raw),
                              "final_sample_count": len(filtered), "outliers_removed": len(raw)-len(filtered),
                              "method": "median" if len(filtered)<5 else "mean_after_outlier_filtering"}
        return result
