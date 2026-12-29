from ooxml.models.ct_custom_sheet_view import CtCustomSheetView
from ooxml.models.ct_custom_sheet_views import CtCustomSheetViews
from ooxml.models.ct_page_margins_2 import CtPageMargins2
from ooxml.models.ct_sheet_data import CtSheetData
from ooxml.models.ct_sheet_dimension import CtSheetDimension
from ooxml.models.ct_sheet_format_pr import CtSheetFormatPr
from ooxml.models.ct_sheet_view import CtSheetView
from ooxml.models.ct_sheet_views import CtSheetViews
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
        default_row_height=15.0
    ),
    sheet_data=CtSheetData(

    ),
    custom_sheet_views=CtCustomSheetViews(
        custom_sheet_view=[
            CtCustomSheetView(
                page_margins=CtPageMargins2(
                    left=0.7,
                    right=0.7,
                    top=0.75,
                    bottom=0.75,
                    header=0.3,
                    footer=0.3
                ),
                guid='{65DF1570-0AD3-41CD-B168-21710110C642}'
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
    )
)
