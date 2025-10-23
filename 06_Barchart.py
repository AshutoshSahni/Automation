from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference

wb = load_workbook('PivotTableOutput.xlsx')
sheet = wb['PivotTable']


min_column = wb.active.min_column
max_column = wb.active.max_column 
min_row = wb.active.min_row 
max_row = wb.active.max_row 

barchart = BarChart()
data = Reference(sheet, min_col = min_column + 1, max_col = max_column, min_row = min_row, max_row = max_row)
categories = Reference(sheet, min_col = min_column, max_col= min_column, min_row = min_row + 1, max_row = max_row)

barchart.add_data(data, titles_from_data=True)
barchart.set_categories(categories)
barchart.title = "Sales by Product"
barchart.style = 2

sheet.add_chart(barchart, "H10")

wb.save('BarchartOutput.xlsx')