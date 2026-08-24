from pathlib import Path
import pandas as pd
import openpyxl
from app.core.constants import SUPPORTED_EXTENSIONS
from app.core.exceptions import FileValidationError

class ExcelReader:
    def validate_file(self, file_path):
        path = Path(file_path)
        if not path.exists() or not path.is_file():
            raise FileValidationError("Excel file does not exist.")
        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            raise FileValidationError("Unsupported Excel format.")
        if path.stat().st_size == 0:
            raise FileValidationError("Excel file is empty.")
        return path

    def read_all_sheets(self, file_path):
        path = self.validate_file(file_path)
        try:
            return pd.read_excel(path, sheet_name=None, header=None, engine=None)
        except Exception as exc:
            raise FileValidationError("Could not read workbook.", {"error": str(exc)})

    def inspect_metadata(self, file_path):
        path = self.validate_file(file_path)
        if path.suffix.lower() != ".xlsx":
            return {"sheet_names": list(self.read_all_sheets(file_path).keys())}
        wb = openpyxl.load_workbook(path, read_only=True, data_only=False)
        return {"sheet_names": wb.sheetnames}
