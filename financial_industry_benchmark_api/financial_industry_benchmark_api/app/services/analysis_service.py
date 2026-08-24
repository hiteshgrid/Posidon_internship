from app.services.excel_reader import ExcelReader
from app.services.workbook_inspector import WorkbookInspector
from app.services.metric_table_detector import MetricTableDetector
from app.services.direct_ratio_extractor import DirectRatioExtractor
from app.services.field_mapper import FieldMapper
from app.services.value_resolver import ValueResolver
from app.services.data_validator import DataValidator
from app.services.formula_engine import FormulaEngine

class AnalysisService:
    def __init__(self):
        self.reader = ExcelReader()
        self.inspector = WorkbookInspector()
        self.table_detector = MetricTableDetector()
        self.direct_extractor = DirectRatioExtractor()
        self.mapper = FieldMapper()
        self.resolver = ValueResolver()
        self.validator = DataValidator()
        self.formula_engine = FormulaEngine()

    def analyze_workbook(self, file_path, requested_year=None):
        workbook = self.reader.read_all_sheets(file_path)
        report = self.inspector.inspect(workbook)
        ratio_table = self.table_detector.find_ratio_table(workbook)
        if ratio_table:
            direct = self.direct_extractor.extract(workbook, ratio_table, requested_year)
            return {"workbook_report": report, "detected_fields": {}, "extracted_data": {},
                    "calculated_metrics": direct["metrics"], "selected_year": direct["selected_year"],
                    "analysis_method": direct["source"], "warnings": []}
        detected = self.mapper.detect_fields(workbook)
        extracted = {}
        for field, location in detected.items():
            df = workbook[location["sheet"]]
            extracted[field] = self.resolver.resolve_nearby_value(df, location["row"], location["column"])
        validated = self.validator.validate_numeric_values(extracted)
        return {"workbook_report": report, "detected_fields": detected, "extracted_data": validated["data"],
                "calculated_metrics": self.formula_engine.calculate_metrics(validated["data"]),
                "selected_year": requested_year, "analysis_method": "raw_data_formula_engine",
                "warnings": validated["warnings"]}
