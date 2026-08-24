import math

class DataValidator:
    def validate_numeric_values(self, data):
        cleaned, warnings = {}, []
        for key, value in data.items():
            try:
                number = float(value)
                if not math.isfinite(number):
                    cleaned[key] = None
                    warnings.append(f"{key} is not finite.")
                else:
                    cleaned[key] = number
            except (ValueError, TypeError):
                cleaned[key] = None
                if value is not None: warnings.append(f"{key} is not numeric.")
        return {"data": cleaned, "warnings": warnings}
