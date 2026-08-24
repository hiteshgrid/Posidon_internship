class ValueResolver:
    def to_number(self, value):
        if value is None: return None
        try:
            text = str(value).replace(",", "").strip()
            is_percent = "%" in text
            number = float(text.replace("%", ""))
            return number / 100 if is_percent else number
        except (ValueError, TypeError):
            return None

    def resolve_nearby_value(self, df, row, column):
        candidates = []
        for c in range(column + 1, df.shape[1]):
            value = self.to_number(df.iloc[row, c])
            if value is not None: candidates.append(value)
        for r in range(row + 1, min(df.shape[0], row + 4)):
            value = self.to_number(df.iloc[r, column])
            if value is not None: candidates.append(value)
        return candidates[0] if candidates else None
