# Hospital Patient Experience & Operations Dashboard (AI-assisted)

An analyst-led, AI-assisted workflow that turns a 100-record hospital patient-interaction dataset into a management dashboard and supporting deliverables.

## Project outcome

This repository documents how the analyst used ChatGPT as a productivity partner to:
1. Inspect the supplied CSV and identify useful operational fields.
2. Translate the manager's dashboard reference into KPIs, filters and visuals.
3. Generate an interactive HTML dashboard.
4. Produce a Word report version.
5. Produce an Excel workbook with a dashboard, charts and filterable source records.
6. Package the workflow, prompts and outputs so the work can be reviewed and reproduced.

> **Important data governance note:** The original CSV is intentionally not included in this public-ready ZIP. Before publishing any hospital-related dataset, confirm that it is synthetic or properly de-identified and that you have permission to share it. Do not upload patient-identifiable or confidential clinical information to GitHub.

## Repository structure

```text
hospital-dashboard-ai-github/
├── README.md
├── .gitignore
├── requirements.txt
├── prompts/
│   └── AI_PROMPTS.md
├── docs/
│   ├── ANALYST_WORKFLOW.md
│   └── DATA_DICTIONARY.md
├── data/
│   └── README.md
├── src/
│   └── build_excel_dashboard.py
└── deliverables/
    ├── Hospital_Patient_Experience_Dashboard.xlsx
    ├── Hospital_Patient_Experience_Dashboard.docx
    └── hospital_patient_experience_dashboard.html
```

## Quick start

1. Obtain the approved source file: `Hospital_100_Patients_ML_Dataset.csv`.
2. Place it in `data/input/` (create that folder locally; it is ignored by Git).
3. Install Python 3.10+ and dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Build the Excel dashboard:

   ```bash
   python src/build_excel_dashboard.py
   ```

5. Open the generated workbook at `deliverables/Hospital_Patient_Experience_Dashboard.xlsx`.

## Workbook contents

- **Dashboard** — KPI cards and charts for department workload, patient-experience signals and monthly record volume.
- **Patient Records** — all input rows in a formatted Excel table with header filters.
- **Summary Data** — hidden chart-source data.

The dashboard charts and KPI cards are a snapshot of the complete dataset at build time. Excel table filters help inspect the underlying patient records; they do not automatically recalculate the dashboard KPIs or charts.

## Metrics used

- Total records: row count.
- Negative experience: records where `Patient_Experience_Signal` is `Negative`, shown as a share of all records.
- High priority: records where `Priority_Level` is `High`.
- Patient informed: share where `Patient_Informed_Flag` equals 1.
- Structured handover: share where `Structured_Handover_Flag` equals 1.
- Department workload: record count by `Responsible_Department`.
- Monthly volume: record count by `Month_Num`.

## AI use and analyst accountability

ChatGPT was used to help interpret the request, structure the dashboard, draft code and generate presentation files. The analyst remains responsible for validating calculations, checking labels, protecting data and confirming that the dashboard answers the manager's question. See `docs/ANALYST_WORKFLOW.md` and `prompts/AI_PROMPTS.md`.

## Suggested GitHub repository description

`AI-assisted hospital patient experience dashboard built from a 100-record operational dataset, with Excel, Word and interactive HTML outputs.`

## Suggested topics

`data-analytics` `excel-dashboard` `healthcare-analytics` `python` `generative-ai` `chatgpt` `data-visualization`
