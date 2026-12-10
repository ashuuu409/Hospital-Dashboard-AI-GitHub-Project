# Analyst workflow: from raw data to management dashboard

## 1. Understand the business request
The manager wanted an operational view of patient-interaction records, similar to the supplied dashboard screenshot. The analyst treated the screenshot as a layout reference, not as a source of data values.

## 2. Inspect the source data
The supplied file was a CSV containing 100 records and 29 fields. Important fields included:
- `Record_ID`, `Interaction_Date`, `Month_Num`, `Shift`
- `Responsible_Department`, `Priority_Level`, `Priority_Score`
- `Patient_Informed_Flag`, `Structured_Handover_Flag`
- `Patient_Experience_Signal`, `Target_Is_Negative`
- `Scenario`, `Issue_Summary_Text`, `Suggested_Follow_Up_Text`

The dataset was inspected before deciding which fields could support the requested metrics.

## 3. Translate the request into dashboard components

| Manager-facing component | Source field / calculation |
|---|---|
| Total records | Count of rows |
| Negative experience | Count of `Patient_Experience_Signal = Negative` divided by total rows |
| High priority | Count of `Priority_Level = High` |
| Patient informed | Percentage of `Patient_Informed_Flag = 1` |
| Structured handover | Percentage of `Structured_Handover_Flag = 1` |
| Department workload | Count rows grouped by `Responsible_Department` |
| Experience mix | Count by `Patient_Experience_Signal` |
| Monthly volume | Count rows grouped by `Month_Num` |
| Record-level detail | Record ID, date, scenario, department, shift, priority and experience |

## 4. Generate presentation outputs
- HTML: interactive filters, KPI cards, department bars, experience donut and monthly volume chart, plus a searchable record table.
- Word: static management report with KPI summary, charts, department summary and record detail.
- Excel: dashboard sheet, filterable patient-record table and hidden chart-source sheet.

## 5. Validate before sharing
Recommended checks:
1. Confirm source row count and column names.
2. Recalculate each KPI independently in Excel or Python.
3. Confirm percentages use the filtered/full-record denominator stated in the report.
4. Check category spellings and missing values.
5. Confirm chart totals reconcile to the source row count.
6. Review the output for patient identifiers or confidential clinical details.
7. Obtain manager approval before using the dashboard for operational decisions.

## 6. Important limitation
The supplied Excel dashboard is a build-time snapshot: the KPI cards and charts represent the full source dataset. The Patient Records sheet has Excel table filters, but filtering that table does not dynamically recalculate the dashboard visuals. A future enhancement could use PivotTables, slicers, Power Query or formula-driven dashboard calculations.

## 7. Analyst's role vs AI's role
AI assisted with coding, layout, documentation and file generation. The analyst owns data interpretation, metric definitions, quality assurance, privacy decisions and communication of limitations.
