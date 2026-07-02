"""
=========================================================
Professional Report Generator
---------------------------------------------------------
Creates formatted Excel reports.

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

from openpyxl import load_workbook
from openpyxl.styles import Font
from openpyxl.styles import PatternFill
from openpyxl.styles import Alignment
from openpyxl.styles import Border
from openpyxl.styles import Side


HEADER_FILL = PatternFill(

    fill_type="solid",

    fgColor="1F4E78"

)

HEADER_FONT = Font(

    bold=True,

    color="FFFFFF"

)

THIN_BORDER = Border(

    left=Side(style="thin"),

    right=Side(style="thin"),

    top=Side(style="thin"),

    bottom=Side(style="thin")

)


def format_summary(file_path):

    wb = load_workbook(file_path)

    ws = wb.active

    # ======================================

    # Freeze Header

    ws.freeze_panes = "A2"

    # ======================================

    # Auto Filter

    ws.auto_filter.ref = ws.dimensions

    # ======================================

    # Header

    for cell in ws[1]:

        cell.fill = HEADER_FILL

        cell.font = HEADER_FONT

        cell.alignment = Alignment(

            horizontal="center",

            vertical="center"

        )

        cell.border = THIN_BORDER

    # ======================================

    # Auto Width

    for column in ws.columns:

        length = 0

        letter = column[0].column_letter

        for cell in column:

            try:

                length = max(

                    length,

                    len(str(cell.value))

                )

            except:

                pass

        ws.column_dimensions[letter].width = length + 5

    # ======================================

    # Borders

    for row in ws.iter_rows():

        for cell in row:

            cell.border = THIN_BORDER

    # ======================================

    # Currency Columns

    currency_columns = [

        "B",

        "D",

        "E"

    ]

    for col in currency_columns:

        for row in range(2, ws.max_row + 1):

            ws[f"{col}{row}"].number_format = '₹#,##0'

    # ======================================

    # Percentage Columns

    percentage_columns = [

        "F"

    ]

    for col in percentage_columns:

        for row in range(2, ws.max_row + 1):

            ws[f"{col}{row}"].number_format = '0.00%'

    wb.save(file_path)