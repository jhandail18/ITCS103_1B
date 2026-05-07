import openpyxl as op  

work = op.Workbook()
sheet = work.active

sheet['A1'] = "Janelle"
sheet['B1'] = "Janelle"
sheet['C1'] = "Janelle"

sheet['A2'] = "Janelle"
sheet['B2'] = "Janelle"
sheet['B2'] = "Janelle"

work.save("try.xlsx")