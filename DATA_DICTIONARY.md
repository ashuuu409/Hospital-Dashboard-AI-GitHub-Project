# Data dictionary (selected fields)

The source CSV contains 29 columns. This summary lists the fields used directly in the dashboard and workflow.

| Field | Use in dashboard | Meaning from field name / observed values |
|---|---|---|
| `Record_ID` | Record table | Record-level identifier |
| `Interaction_Date` | Record table | Date of interaction |
| `Month_Num` | Monthly chart | Month number used for monthly aggregation |
| `Shift` | Record table / potential filter | Shift category |
| `Scenario` | Record table | Interaction scenario |
| `Responsible_Department` | Department chart | Department assigned responsibility |
| `Priority_Level` | KPI / record table | Priority category |
| `Patient_Informed_Flag` | KPI | Binary flag; 1 counted as informed |
| `Structured_Handover_Flag` | KPI | Binary flag; 1 counted as structured handover |
| `Patient_Experience_Signal` | Experience chart / KPI | Experience category; `Negative` counted as negative |
| `Target_Is_Negative` | Available for analysis | Target label; not used for the dashboard KPI shown |

Other fields include patient/record identifiers, record origin, quarter, weekday, weekend indicator, interaction hour, scenario variant, domains and subcategories, priority score, target SLA, opening styles, word counts, issue summary and suggested follow-up text.

This dictionary is based on the source column names and observed dataset values. Confirm business definitions with the data owner before treating any field as a formal clinical or operational measure.
