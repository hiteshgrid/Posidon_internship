class SafeScoringEngine:
    def calculate_metric_score(self, client_value, benchmark_value, direction):
        if client_value is None or benchmark_value is None: return None
        c, b = float(client_value), float(benchmark_value)
        if c == 0 and b == 0: return 100.0
        if b == 0:
            return 150.0 if direction == "higher" and c > 0 else (100.0 if direction == "lower" and c <= 0 else 0.0)
        if c < 0 or b < 0:
            distance = abs(c - b) / max(abs(b), 1.0)
            return round(max(0.0, min(200.0, 100.0 - distance * 100.0)), 2)
        if direction == "higher":
            score = c / b * 100
        elif direction == "lower":
            score = b / c * 100 if c != 0 else 200
        else:
            raise ValueError(f"Invalid direction: {direction}")
        return round(max(0.0, min(200.0, score)), 2)

    def calculate_final_score(self, metric_scores, metric_config):
        total, weight_total = 0.0, 0.0
        for metric, score in metric_scores.items():
            if score is None or metric not in metric_config: continue
            weight = float(metric_config[metric].get("weight", 0))
            if weight > 0:
                total += score * weight
                weight_total += weight
        return round(total / weight_total, 2) if weight_total else None
