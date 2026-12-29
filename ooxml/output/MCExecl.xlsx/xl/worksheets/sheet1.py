from ooxml.models.ct_cell import CtCell
from ooxml.models.ct_col import CtCol
from ooxml.models.ct_cols import CtCols
from ooxml.models.ct_page_margins_2 import CtPageMargins2
from ooxml.models.ct_phonetic_pr import CtPhoneticPr
from ooxml.models.ct_row_2 import CtRow2
from ooxml.models.ct_sheet_data import CtSheetData
from ooxml.models.ct_sheet_dimension import CtSheetDimension
from ooxml.models.ct_sheet_format_pr import CtSheetFormatPr
from ooxml.models.ct_sheet_view import CtSheetView
from ooxml.models.ct_sheet_views import CtSheetViews
from ooxml.models.st_cell_type import StCellType
from ooxml.models.st_phonetic_type import StPhoneticType
from ooxml.models.worksheet import Worksheet


obj = Worksheet(
    dimension=CtSheetDimension(
        ref='A1'
    ),
    sheet_views=CtSheetViews(
        sheet_view=[
            CtSheetView(
                tab_selected=True,
                workbook_view_id=0
            ),
        ]
    ),
    sheet_format_pr=CtSheetFormatPr(
        default_row_height=13.5
    ),
    cols=[
        CtCols(
            col=[
                CtCol(
                    min=1,
                    max=1,
                    width=26.125,
                    custom_width=True
                ),
            ]
        ),
    ],
    sheet_data=CtSheetData(
        row=[
            CtRow2(
                c=[
                    CtCell(
                        v='0',
                        r='A1',
                        t=StCellType.S
                    ),
                ],
                r=1,
                spans=[
                    '1:1',
                ]
            ),
        ]
    ),
    phonetic_pr=CtPhoneticPr(
        font_id=1,
        type_value=StPhoneticType.NO_CONVERSION
    ),
    page_margins=CtPageMargins2(
        left=0.7,
        right=0.7,
        top=0.75,
        bottom=0.75,
        header=0.3,
        footer=0.3
    )
)
