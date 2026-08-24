class YearResolver:
    def normalize_year(self, value):
        if value is None: return None
        text = str(value).strip()
        if text.lower() in {"term", "terminal", "terminal year"}: return "term"
        try:
            year = int(float(text))
            return str(year) if 1900 <= year <= 2200 else None
        except (ValueError, TypeError):
            return None

    def find_year_row(self, df):
        best = None
        for r in range(df.shape[0]):
            mapping = {}
            for c in range(df.shape[1]):
                year = self.normalize_year(df.iloc[r, c])
                if year: mapping[year] = c
            if len(mapping) >= 2 and (best is None or len(mapping) > len(best[1])):
                best = (r, mapping)
        return best

    def select_year(self, years, requested_year=None):
        if not years: raise ValueError("No year columns available.")
        if requested_year:
            normalized = self.normalize_year(requested_year)
            if normalized in years: return normalized
            raise ValueError(f"Requested year '{requested_year}' is not available.")
        numeric = [int(y) for y in years if y.isdigit()]
        return str(max(numeric)) if numeric else ("term" if "term" in years else next(iter(years)))
