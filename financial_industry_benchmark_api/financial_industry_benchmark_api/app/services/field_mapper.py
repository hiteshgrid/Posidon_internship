import re
from difflib import SequenceMatcher
from app.core.constants import FIELD_ALIASES, MIN_MAPPING_CONFIDENCE

class FieldMapper:
    def normalize(self, value):
        if value is None: return ""
        text = str(value).lower().replace("_", " ").replace("-", " ")
        text = re.sub(r"[^a-z0-9\s]", "", text)
        return re.sub(r"\s+", " ", text).strip()

    def detect_fields(self, workbook_data):
        results = {}
        for sheet_name, df in workbook_data.items():
            for r in range(df.shape[0]):
                for c in range(df.shape[1]):
                    text = self.normalize(df.iloc[r, c])
                    if not text: continue
                    for field, aliases in FIELD_ALIASES.items():
                        best = max((SequenceMatcher(None, text, self.normalize(a)).ratio() * 100 for a in aliases), default=0)
                        if text in [self.normalize(a) for a in aliases]: best = 100
                        if best >= MIN_MAPPING_CONFIDENCE:
                            candidate = {"sheet": sheet_name, "row": r, "column": c,
                                         "confidence": round(best, 2), "label": str(df.iloc[r, c])}
                            if field not in results or candidate["confidence"] > results[field]["confidence"]:
                                results[field] = candidate
        return results
