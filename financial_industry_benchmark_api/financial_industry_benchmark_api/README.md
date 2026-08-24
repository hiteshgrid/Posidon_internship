# Financial Industry Benchmark Analysis API

## What it does
- Admin uploads multiple industry/company Excel files.
- System extracts or calculates standard financial ratios.
- Robust benchmark is created using median/mean with basic outlier filtering.
- Benchmark versions are saved.
- Client uploads its company Excel file.
- Same analysis pipeline is applied.
- Client score is compared against the industry standard (100).

## Run
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open:
- http://127.0.0.1:8000/docs

## Main endpoints
### Admin
`POST /admin/upload-industry-data`

Form fields:
- industry_name
- requested_year (optional)
- files (multiple Excel files)

### Client
`POST /client/analyze`

Form fields:
- industry_name
- requested_year (optional)
- file (single Excel file)

## Architecture
Excel -> Inspection -> Direct Ratio Extraction OR Raw Field Mapping -> Standard Metrics
Admin -> Benchmark -> Versioned Storage
Client -> Same Metrics -> Safe Scoring -> Gap Analysis

## Note
Industry-specific weights and formulas should be customized through `app/industry_configs/`.
