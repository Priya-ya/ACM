import pandas as pd
import openpyxl

def read_test_data(path):
    wb = openpyxl.load_workbook(path)
    sheet = wb.active
    headers = [cell.value for cell in sheet[1]]
    data = []

    for row in sheet.iter_rows(min_row=2, values_only=True):
        row_dict = dict(zip(headers, row))
        data.append(row_dict)
    return data