# Utilities/ExcelUtilities.py
import openpyxl

class ExcelUtilites:

    @staticmethod
    def _get_sheet(file, sheetname):
        wb = openpyxl.load_workbook(file)
        if sheetname in wb.sheetnames:
            return wb, wb[sheetname]
        return wb, wb.active  # Fallback to active sheet if name doesn't match exactly

    @staticmethod
    def get_row(file, sheetname):
        wb, sheet = ExcelUtilites._get_sheet(file, sheetname)
        return sheet.max_row

    @staticmethod
    def read_data(file, sheetname, n_row, n_column):
        wb, sheet = ExcelUtilites._get_sheet(file, sheetname)
        return sheet.cell(n_row, n_column).value

    @staticmethod
    def write_data(file, sheetname, n_row, n_column, value):
        wb, sheet = ExcelUtilites._get_sheet(file, sheetname)
        sheet.cell(n_row, n_column).value = value
        wb.save(file)