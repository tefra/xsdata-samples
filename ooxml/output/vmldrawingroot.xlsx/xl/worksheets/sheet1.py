from ooxml.models.ct_legacy_drawing import CtLegacyDrawing
from ooxml.models.ct_page_margins_2 import CtPageMargins2
from ooxml.models.ct_row_2 import CtRow2
from ooxml.models.ct_selection import CtSelection
from ooxml.models.ct_sheet_data import CtSheetData
from ooxml.models.ct_sheet_dimension import CtSheetDimension
from ooxml.models.ct_sheet_format_pr import CtSheetFormatPr
from ooxml.models.ct_sheet_view import CtSheetView
from ooxml.models.ct_sheet_views import CtSheetViews
from ooxml.models.worksheet import Worksheet


obj = Worksheet(
    dimension=CtSheetDimension(
        ref='A1:D3'
    ),
    sheet_views=CtSheetViews(
        sheet_view=[
            CtSheetView(
                selection=[
                    CtSelection(
                        active_cell='B3',
                        sqref=[
                            'B3',
                        ]
                    ),
                ],
                tab_selected=True,
                workbook_view_id=0
            ),
        ]
    ),
    sheet_format_pr=CtSheetFormatPr(
        default_row_height=15.0
    ),
    sheet_data=CtSheetData(
        row=[
            CtRow2(
                r=1,
                spans=[
                    '1:4',
                ]
            ),
            CtRow2(
                r=3,
                spans=[
                    '1:4',
                ]
            ),
        ]
    ),
    page_margins=CtPageMargins2(
        left=0.7,
        right=0.7,
        top=0.75,
        bottom=0.75,
        header=0.3,
        footer=0.3
    ),
    legacy_drawing=CtLegacyDrawing(
        id='rId1'
    )
)
