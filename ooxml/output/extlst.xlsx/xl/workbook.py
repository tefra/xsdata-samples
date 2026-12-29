from ooxml.models.ct_book_view import CtBookView
from ooxml.models.ct_book_views import CtBookViews
from ooxml.models.ct_calc_pr import CtCalcPr
from ooxml.models.ct_file_version import CtFileVersion
from ooxml.models.ct_pivot_cache import CtPivotCache
from ooxml.models.ct_pivot_caches import CtPivotCaches
from ooxml.models.ct_sheet import CtSheet
from ooxml.models.ct_sheets import CtSheets
from ooxml.models.ct_workbook_pr import CtWorkbookPr
from ooxml.models.workbook import Workbook


obj = Workbook(
    file_version=CtFileVersion(
        app_name='xl',
        last_edited='5',
        lowest_edited='5',
        rup_build='9103'
    ),
    workbook_pr=CtWorkbookPr(
        default_theme_version=124226
    ),
    book_views=CtBookViews(
        workbook_view=[
            CtBookView(
                x_window=0,
                y_window=60,
                window_width=15180,
                window_height=7815
            ),
        ]
    ),
    sheets=CtSheets(
        sheet=[
            CtSheet(
                name='Sheet4',
                sheet_id=4,
                id='rId1'
            ),
            CtSheet(
                name='Sheet1',
                sheet_id=1,
                id='rId2'
            ),
            CtSheet(
                name='Sheet2',
                sheet_id=2,
                id='rId3'
            ),
            CtSheet(
                name='Sheet3',
                sheet_id=3,
                id='rId4'
            ),
        ]
    ),
    calc_pr=CtCalcPr(
        calc_id=144315
    ),
    pivot_caches=CtPivotCaches(
        pivot_cache=[
            CtPivotCache(
                cache_id=2,
                id='rId5'
            ),
        ]
    )
)
