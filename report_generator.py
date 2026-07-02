import os
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment


def format_summary(file_path):

    wb = load_workbook(file_path)

    ws = wb.active

    # Header Style
    header_fill = PatternFill(
        fill_type="solid",
        fgColor="1F4E78"
    )

    header_font = Font(
        bold=True,
        color="FFFFFF"
    )

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    # Auto Width
    for column in ws.columns:

        length = 0

        column_letter = column[0].column_letter

        for cell in column:

            try:
                if len(str(cell.value)) > length:
                    length = len(str(cell.value))
            except:
                pass

        ws.column_dimensions[column_letter].width = length + 5

    # Currency Format
    for row in range(2, ws.max_row + 1):

        ws[f"B{row}"].number_format = '₹#,##0'
        ws[f"D{row}"].number_format = '₹#,##0'
        ws[f"E{row}"].number_format = '₹#,##0'

        ws[f"F{row}"].number_format = '0.00%'

    wb.save(file_path)