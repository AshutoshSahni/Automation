from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font

wb = load_workbook('PivotTableOutput.xlsx')
sheet = wb["PivotTable"]

min_column = wb.active.min_column
max_column = wb.active.max_column
min_row = wb.active.min_row
max_row = wb.active.max_row

sheet['A1'] = "Sales Report"
sheet['A2'] = "January"
sheet['A1'].font = Font('Arial', bold=True, size=20)
sheet['A2'].font = Font('Arial', bold=True, size=10)


for i in range(min_column + 1, max_column + 1):
  letter = get_column_letter(i)

  sheet[f'{letter}{max_row + 1}'] = f"=SUM({letter}{min_row + 1}:{letter}{max_row})"
  sheet[f'{letter}{max_row + 1}'].style = 'Currency'

wb.save('Report.xlsx')
