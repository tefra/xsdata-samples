from ooxml.models.ct_book_view import CtBookView
from ooxml.models.ct_book_views import CtBookViews
from ooxml.models.ct_calc_pr import CtCalcPr
from ooxml.models.ct_file_version import CtFileVersion
from ooxml.models.ct_sheet import CtSheet
from ooxml.models.ct_sheets import CtSheets
from ooxml.models.ct_workbook_pr import CtWorkbookPr
from ooxml.models.workbook import Workbook


obj = Workbook(
    file_version=CtFileVersion(
        app_name='xl',
        last_edited='5',
        lowest_edited='5',
        rup_build='9303'
    ),
    workbook_pr=CtWorkbookPr(
        default_theme_version=124226
    ),
    book_views=CtBookViews(
        workbook_view=[
            CtBookView(
                x_window=360,
                y_window=60,
                window_width=14355,
                window_height=12075
            ),
        ]
    ),
    sheets=CtSheets(
        sheet=[
            CtSheet(
                name='Template1',
                sheet_id=1,
                id='rId1'
            ),
            CtSheet(
                name='Template2',
                sheet_id=2,
                id='rId2'
            ),
            CtSheet(
                name='Template3',
                sheet_id=3,
                id='rId3'
            ),
        ]
    ),
    calc_pr=CtCalcPr(
        calc_id=145621
    )
)
