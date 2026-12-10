#!/usr/bin/env python3
"""Build the Excel dashboard workbook from the approved source CSV."""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.chart import BarChart, DoughnutChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "input" / "Hospital_100_Patients_ML_Dataset.csv"
OUTPUT = ROOT / "deliverables" / "Hospital_Patient_Experience_Dashboard.xlsx"

def main():
    if not SOURCE.exists():
        raise SystemExit(f"Source CSV not found: {SOURCE}\nPlace the approved dataset in data/input/.")
    df = pd.read_csv(SOURCE)
    required = {"Responsible_Department","Patient_Experience_Signal","Priority_Level",
                "Patient_Informed_Flag","Structured_Handover_Flag","Month_Num"}
    missing = required - set(df.columns)
    if missing:
        raise SystemExit(f"Missing required columns: {sorted(missing)}")

    wb = Workbook()
    ws = wb.active
    ws.title = "Dashboard"
    records = wb.create_sheet("Patient Records")
    summary = wb.create_sheet("Summary Data")
    navy, blue, pale, grey, white = "173F67", "28649D", "EAF1F8", "66788A", "FFFFFF"
    edge = Side(style="thin", color="D9E2EC")
    ws.sheet_view.showGridLines = False
    ws.merge_cells("A1:N2")
    ws["A1"] = "HOSPITAL PATIENT EXPERIENCE & OPERATIONS DASHBOARD"
    ws["A1"].font = Font(size=18, bold=True, color=white)
    ws["A1"].fill = PatternFill("solid", fgColor=navy)
    ws["A1"].alignment = Alignment(vertical="center")
    for row in ws["A1:N2"]:
        for cell in row: cell.fill = PatternFill("solid", fgColor=navy)
    ws.merge_cells("A3:N3")
    ws["A3"] = f"Operational review of patient interaction records | {len(df)} records | 2026"
    ws["A3"].font = Font(size=10, italic=True, color=grey)

    n = len(df)
    negative = int((df.Patient_Experience_Signal == "Negative").sum())
    high = int((df.Priority_Level == "High").sum())
    informed = int((pd.to_numeric(df.Patient_Informed_Flag, errors="coerce") == 1).sum())
    handover = int((pd.to_numeric(df.Structured_Handover_Flag, errors="coerce") == 1).sum())
    cards = [
        ("TOTAL RECORDS", n, "Patient interaction records", False),
        ("NEGATIVE EXPERIENCE", negative / n if n else 0, f"{negative} negative records", True),
        ("HIGH PRIORITY", high, "Cases marked high priority", False),
        ("PATIENT INFORMED", informed / n if n else 0, f"{informed} records informed", True),
        ("STRUCTURED HANDOVER", handover / n if n else 0, f"{handover} records handed over", True),
    ]
    ws.merge_cells("A5:N5"); ws["A5"] = "DASHBOARD OVERVIEW"
    ws["A5"].font = Font(bold=True, color=white); ws["A5"].fill = PatternFill("solid", fgColor=blue)
    for row in ws["A5:N5"]:
        for cell in row: cell.fill = PatternFill("solid", fgColor=blue)
    starts = [1,4,7,10,13]
    for (label, value, hint, percent), col in zip(cards, starts):
        a, b = get_column_letter(col), get_column_letter(min(col+1,14))
        ws.merge_cells(f"{a}7:{b}7"); ws.merge_cells(f"{a}8:{b}9"); ws.merge_cells(f"{a}10:{b}10")
        for rr, val in [(7,label),(8,value),(10,hint)]:
            cell = ws[f"{a}{rr}"]; cell.value = val
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.fill = PatternFill("solid", fgColor=pale if rr == 7 else "F8FAFD")
            cell.font = Font(size=8 if rr != 8 else 20, bold=(rr != 10), color=grey if rr != 8 else navy)
        if percent: ws[f"{a}8"].number_format = "0%"
        for rr in range(7,11):
            for cc in range(col, min(col+2,14)+1):
                ws.cell(rr,cc).border = Border(left=edge,right=edge,top=edge,bottom=edge)

    dept = df.Responsible_Department.value_counts()
    summary.append(["Responsible Department","Records"])
    for name,count in dept.items(): summary.append([name,int(count)])
    sig = df.Patient_Experience_Signal.value_counts()
    summary["D1"], summary["E1"] = "Experience Signal", "Records"
    for i,(name,count) in enumerate(sig.items(),2):
        summary.cell(i,4,name); summary.cell(i,5,int(count))
    monthly = df.groupby("Month_Num").size().reindex(range(1,13),fill_value=0)
    summary["G1"], summary["H1"] = "Month", "Records"
    for i,count in enumerate(monthly.values,2):
        summary.cell(i,7,i-1); summary.cell(i,8,int(count))
    for cell in summary[1]:
        cell.font = Font(bold=True,color=white); cell.fill = PatternFill("solid",fgColor=navy)

    bar = BarChart(); bar.type = "bar"; bar.style = 10
    bar.title = "Issues by Responsible Department"; bar.x_axis.title = "Records"
    bar.add_data(Reference(summary,min_col=2,min_row=1,max_row=len(dept)+1),titles_from_data=True)
    bar.set_categories(Reference(summary,min_col=1,min_row=2,max_row=len(dept)+1))
    bar.height=8; bar.width=15; bar.legend=None; ws.add_chart(bar,"A13")

    donut = DoughnutChart(); donut.title = "Patient Experience Signal"; donut.holeSize = 60
    donut.add_data(Reference(summary,min_col=5,min_row=1,max_row=len(sig)+1),titles_from_data=True)
    donut.set_categories(Reference(summary,min_col=4,min_row=2,max_row=len(sig)+1))
    donut.height=8; donut.width=12; donut.dataLabels=DataLabelList(); donut.dataLabels.showPercent=True
    ws.add_chart(donut,"H13")

    records.sheet_view.showGridLines = False
    for j,name in enumerate(df.columns,1):
        c=records.cell(1,j,name); c.font=Font(bold=True,color=white)
        c.fill=PatternFill("solid",fgColor=navy); c.alignment=Alignment(wrap_text=True)
    for i,row in enumerate(df.itertuples(index=False,name=None),2):
        for j,value in enumerate(row,1):
            if pd.isna(value): value=None
            c=records.cell(i,j,value)
            if i%2==0: c.fill=PatternFill("solid",fgColor="F7FAFD")
    records.freeze_panes="A2"
    table=Table(displayName="PatientRecords",ref=records.dimensions)
    table.tableStyleInfo=TableStyleInfo(name="TableStyleMedium2",showRowStripes=True)
    records.add_table(table)
    for j,name in enumerate(df.columns,1):
        maxlen=max([len(name)]+[min(40,len(str(x))) for x in df[name].fillna("").astype(str).head(100)])
        records.column_dimensions[get_column_letter(j)].width=max(12,min(35,maxlen+2))
        if name in ("Issue_Summary_Text","Suggested_Follow_Up_Text"):
            records.column_dimensions[get_column_letter(j)].width=48
    summary.sheet_state="hidden"
    for j in range(1,15): ws.column_dimensions[get_column_letter(j)].width=13
    ws.freeze_panes="A6"
    ws.sheet_properties.pageSetUpPr.fitToPage=True
    ws.page_setup.fitToWidth=1; ws.page_setup.orientation="landscape"
    OUTPUT.parent.mkdir(parents=True,exist_ok=True)
    wb.save(OUTPUT)
    print(f"Created {OUTPUT}")

if __name__ == "__main__":
    main()
