class AnalysisError(Exception):
    def __init__(self, message, error_code="ANALYSIS_ERROR", details=None):
        super().__init__(message)
        self.message = message
        self.error_code = error_code
        self.details = details or {}

class FileValidationError(AnalysisError):
    def __init__(self, message, details=None):
        super().__init__(message, "FILE_VALIDATION_ERROR", details)

class WorkbookValidationError(AnalysisError):
    def __init__(self, message, details=None):
        super().__init__(message, "WORKBOOK_VALIDATION_ERROR", details)

class MissingDataError(AnalysisError):
    def __init__(self, message, missing_fields=None):
        super().__init__(message, "MISSING_DATA_ERROR",
                         {"missing_fields": missing_fields or []})

class FormulaCalculationError(AnalysisError):
    def __init__(self, message, details=None):
        super().__init__(message, "FORMULA_CALCULATION_ERROR", details)

class BenchmarkError(AnalysisError):
    def __init__(self, message, details=None):
        super().__init__(message, "BENCHMARK_ERROR", details)
