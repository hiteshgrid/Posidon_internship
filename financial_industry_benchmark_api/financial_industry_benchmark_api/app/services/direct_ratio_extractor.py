from app.services.year_resolver import YearResolver

class DirectRatioExtractor:
    def __init__(self):
        self.year_resolver = YearResolver()

    def extract(self, workbook_data, ratio_table, requested_year=None):
        df = workbook_data[ratio_table["sheet_name"]]
        found = self.year_resolver.find_year_row(df)
        if not found:
            raise ValueError("Ratio table found but year row could not be detected.")
        year_row, years = found
        selected_year = self.year_resolver.select_year(years, requested_year)
        selected_col = years[selected_year]
        metrics = {}
        for metric, info in ratio_table["headers"].items():
            value = df.iloc[info["row"], selected_col]
            try:
                metrics[metric] = None if value is None else float(value)
            except (ValueError, TypeError):
                metrics[metric] = None
        return {"metrics": metrics, "selected_year": selected_year, "source": "direct_ratio_table"}
