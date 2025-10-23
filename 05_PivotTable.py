import pandas as pd

df = pd.read_excel('SampleSales.xlsx')
df = df[['Product', 'Quantity', 'TotalPrice']]
pivot_table = pd.pivot_table(df, index='Product', values=['Quantity', 'TotalPrice'], aggfunc='sum')
print(pivot_table)
pivot_table.to_excel('PivotTableOutput.xlsx', sheet_name='PivotTable', startrow=3, startcol=3)