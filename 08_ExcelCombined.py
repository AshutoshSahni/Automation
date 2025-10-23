import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font

month = input("Enter the month for the sales report (e.g., January): ")

''' Load the existing workbook & create pivot table '''
df = pd.read_excel('SampleSales.xlsx')  # Load the sales data
df = df[['Product', 'Quantity', 'TotalPrice']] # Select relevant columns 
pivot_table = pd.pivot_table(df, index='Product', values=['Quantity', 'TotalPrice'], aggfunc='sum') # Create pivot table
pivot_table.to_excel('PivotTableOutput.xlsx', sheet_name='PivotTable', startrow=3, startcol=3) # Save pivot table to Excel

print(pivot_table)

'''Create a Bar Chart for the Pivot Table'''
wb = load_workbook('PivotTableOutput.xlsx')  # Load the workbook
ws = wb['PivotTable']  # Select the pivot table sheet

min_column = wb.active.min_column
max_column = wb.active.max_column
min_row = wb.active.min_row
max_row = wb.active.max_row

barchart = BarChart()
data = Reference(ws, min_col=min_column + 1, max_col=max_column, min_row=min_row, max_row=max_row)
categories = Reference(ws, min_col=min_column, max_col=min_column, min_row=min_row + 1, max_row=max_row)
barchart.add_data(data, titles_from_data=True)
barchart.set_categories(categories)
barchart.title = "Sales by Product"
barchart.style = 2
ws.add_chart(barchart, f"{get_column_letter(max_column + 2)}{min_row}")  # Add the chart to the sheet

''' Add Titles and Totals to the Worksheet '''

ws['A1'] = "Sales Report"
ws['A1'].font = Font('Arial', bold=False, size=20)
ws['A2'] = month
ws['A2'].font = Font('Arial', bold=True, size=10)

for i in range(min_column, max_column + 1):
  letter = get_column_letter(i)
  ws[f"{letter}{max_row + 1}"] = f"=SUM({letter}{min_row + 1}:{letter}{max_row})"  # Add totals row
  ws[f"{letter}{max_row + 1}"].style = 'Currency'

wb.save('Barchart.xlsx')  # Save the workbook with the chart

