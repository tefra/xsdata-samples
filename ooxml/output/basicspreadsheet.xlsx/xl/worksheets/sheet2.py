from ooxml.models.ct_cell import CtCell
from ooxml.models.ct_color_3 import CtColor3
from ooxml.models.ct_page_margins_2 import CtPageMargins2
from ooxml.models.ct_phonetic_pr import CtPhoneticPr
from ooxml.models.ct_row_2 import CtRow2
from ooxml.models.ct_selection import CtSelection
from ooxml.models.ct_sheet_data import CtSheetData
from ooxml.models.ct_sheet_dimension import CtSheetDimension
from ooxml.models.ct_sheet_format_pr import CtSheetFormatPr
from ooxml.models.ct_sheet_pr import CtSheetPr
from ooxml.models.ct_sheet_view import CtSheetView
from ooxml.models.ct_sheet_views import CtSheetViews
from ooxml.models.st_cell_type import StCellType
from ooxml.models.st_phonetic_type import StPhoneticType
from ooxml.models.worksheet import Worksheet


obj = Worksheet(
    sheet_pr=CtSheetPr(
        tab_color=CtColor3(
            theme=5
        )
    ),
    dimension=CtSheetDimension(
        ref='A1:C4'
    ),
    sheet_views=CtSheetViews(
        sheet_view=[
            CtSheetView(
                selection=[
                    CtSelection(
                        sqref=[
                            'A1:C4',
                        ]
                    ),
                ],
                workbook_view_id=0
            ),
        ]
    ),
    sheet_format_pr=CtSheetFormatPr(
        default_row_height=13.5
    ),
    sheet_data=CtSheetData(
        row=[
            CtRow2(
                c=[
                    CtCell(
                        v='30',
                        r='A1',
                        t=StCellType.S
                    ),
                    CtCell(
                        v='31',
                        r='B1',
                        t=StCellType.S
                    ),
                    CtCell(
                        v='32',
                        r='C1',
                        t=StCellType.S
                    ),
                ],
                r=1,
                spans=[
                    '1:3',
                ]
            ),
            CtRow2(
                c=[
                    CtCell(
                        v='1',
                        r='A2'
                    ),
                    CtCell(
                        v='2',
                        r='B2'
                    ),
                    CtCell(
                        v='3',
                        r='C2'
                    ),
                ],
                r=2,
                spans=[
                    '1:3',
                ]
            ),
            CtRow2(
                c=[
                    CtCell(
                        v='3',
                        r='A3'
                    ),
                    CtCell(
                        v='4',
                        r='B3'
                    ),
                    CtCell(
                        v='5',
                        r='C3'
                    ),
                ],
                r=3,
                spans=[
                    '1:3',
                ]
            ),
            CtRow2(
                c=[
                    CtCell(
                        v='8',
                        r='A4'
                    ),
                    CtCell(
                        v='7',
                        r='B4'
                    ),
                    CtCell(
                        v='6',
                        r='C4'
                    ),
                ],
                r=4,
                spans=[
                    '1:3',
                ]
            ),
        ]
    ),
    phonetic_pr=CtPhoneticPr(
        font_id=10,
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
