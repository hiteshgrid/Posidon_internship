from app.core.exceptions import WorkbookValidationError

class WorkbookInspector:
    def inspect(self, workbook_data):
        if not workbook_data:
            raise WorkbookValidationError("Workbook contains no readable sheets.")
        sheets = []
        for name, df in workbook_data.items():
            non_empty = int(df.notna().sum().sum())
            sheets.append({"sheet_name": name, "rows": int(df.shape[0]), "columns": int(df.shape[1]),
                           "non_empty_cells": non_empty, "is_empty": non_empty == 0})
        if not any(not s["is_empty"] for s in sheets):
            raise WorkbookValidationError("All workbook sheets are empty.")
        return {"total_sheets": len(sheets), "sheets": sheets}
