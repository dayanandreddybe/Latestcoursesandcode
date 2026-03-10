import openpyxl
book=openpyxl.load_workbook('C:\\Users\\Dayananda Reddy\\OneDrive\\Desktop\\Book2.xlsx')
sheet=book['Sheet2']
cell=sheet.cell(row=1,column=2)
print(cell.value)
sheet.cell(row=2,column=2).value ="Welcome"
print(sheet.cell(row=2,column=2).value)
#to get maximum rows
print(sheet.max_row)
#to get maximum column
print(sheet.max_column)
for i in range(2,sheet.max_row+1):
    if sheet.cell(row=i,column=1).value == "Welcome":
        for j in range(1,sheet.max_column+1):
            print(sheet.cell(row=i,column=j).value)