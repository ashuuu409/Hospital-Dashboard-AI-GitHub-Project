# AI prompt log (adapted from the working conversation)

This file records the key prompt patterns used in the project. The prompts below are cleaned up for documentation; they are not a verbatim transcript.

## Prompt 1 — Build a dashboard from the supplied dataset and visual reference

> Act as a data analyst. Review the attached hospital patient-interaction dataset and the dashboard reference image. Create a dashboard that follows the reference layout and uses the actual dataset. Include relevant KPI cards, filters, department-level issue counts, patient-experience signals and useful operational trends. Do not invent values; calculate all metrics from the source data. Make the result easy for a manager to understand.

## Prompt 2 — Convert the dashboard into a Word document

> Convert the completed dashboard into an editable Microsoft Word document. Preserve the key metrics and include charts, a department summary and patient-record detail. Use a clean professional layout suitable for management review.

## Prompt 3 — Convert the dashboard into Excel

> Create an Excel workbook version of the hospital dashboard. Include a dashboard sheet with KPI cards and charts, a patient-record sheet containing the full source data with filters, and a summary-data sheet for chart calculations. Use clear formatting and make the workbook editable.

## Prompt 4 — Prepare a GitHub project package

> Act as an analyst and document the end-to-end AI-assisted workflow: how the source data was reviewed, how the manager's dashboard requirements were translated into metrics and visuals, how the HTML/Word/Excel outputs were generated, and what files should be included in a GitHub repository. Include reproducibility instructions and data-privacy safeguards.

## Prompting lessons

- State the role (analyst) and intended audience (manager).
- Attach both the data and visual reference when asking for a dashboard.
- Specify the output format (HTML, DOCX or XLSX) explicitly.
- Name the required KPIs and filters where known.
- Ask the model to calculate from source fields and avoid fabricated numbers.
- Request an explanation of assumptions and validation steps.
- Keep confidential data out of public repositories.
