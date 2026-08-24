import re

class MetricTableDetector:
    METRIC_ALIASES = {
        "quick_ratio": ["quick ratio"],
        "ev_ebitda": ["ev/ebitda", "ev ebitda"],
        "debt_ebitda": ["debt/ebitda", "debt ebitda"],
        "fcf_revenue": ["fcf/revenue", "fcf revenue"],
        "fcf_ebitda": ["fcf/ebitda", "fcf ebitda"],
        "fcf_ev": ["fcf/ev", "fcf ev"],
        "roe": ["roe", "return on equity"],
        "gross_margin": ["gross margin"],
        "ebitda_margin": ["ebitda margin"],
    }

    def normalize(self, value):
        if value is None: return ""
        return re.sub(r"\s+", " ", str(value).lower().replace("_", " ").strip())

    def find_ratio_table(self, workbook_data):
        best = None
        for sheet_name, df in workbook_data.items():
            headers = {}
            for r in range(df.shape[0]):
                for c in range(df.shape[1]):
                    value = self.normalize(df.iloc[r, c])
                    for metric, aliases in self.METRIC_ALIASES.items():
                        if value in aliases:
                            headers[metric] = {"row": r, "column": c}
            candidate = {"sheet_name": sheet_name, "headers": headers, "metric_count": len(headers)}
            if best is None or candidate["metric_count"] > best["metric_count"]:
                best = candidate
        return best if best and best["metric_count"] >= 3 else None
