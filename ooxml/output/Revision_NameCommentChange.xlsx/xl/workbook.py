from ooxml.models.ct_book_view import CtBookView
from ooxml.models.ct_book_views import CtBookViews
from ooxml.models.ct_calc_pr import CtCalcPr
from ooxml.models.ct_custom_workbook_view import CtCustomWorkbookView
from ooxml.models.ct_custom_workbook_views import CtCustomWorkbookViews
from ooxml.models.ct_defined_name import CtDefinedName
from ooxml.models.ct_defined_names import CtDefinedNames
from ooxml.models.ct_file_version import CtFileVersion
from ooxml.models.ct_sheet import CtSheet
from ooxml.models.ct_sheets import CtSheets
from ooxml.models.ct_workbook_pr import CtWorkbookPr
from ooxml.models.st_comments import StComments
from ooxml.models.workbook import Workbook


obj = Workbook(
    file_version=CtFileVersion(
        app_name='xl',
        last_edited='4',
        lowest_edited='4',
        rup_build='4505'
    ),
    workbook_pr=CtWorkbookPr(
        default_theme_version=124226
    ),
    book_views=CtBookViews(
        workbook_view=[
            CtBookView(
                x_window=360,
                y_window=315,
                window_width=12000,
                window_height=7815,
                active_tab=2
            ),
        ]
    ),
    sheets=CtSheets(
        sheet=[
            CtSheet(
                name='Sheet1',
                sheet_id=1,
                id='rId1'
            ),
            CtSheet(
                name='Sheet2',
                sheet_id=2,
                id='rId2'
            ),
            CtSheet(
                name='Sheet3',
                sheet_id=3,
                id='rId3'
            ),
        ]
    ),
    defined_names=CtDefinedNames(
        defined_name=[
            CtDefinedName(
                value='Sheet3!$A$1',
                name='myName',
                comment='This is my New and improved Comment'
            ),
        ]
    ),
    calc_pr=CtCalcPr(
        calc_id=125725
    ),
    custom_workbook_views=CtCustomWorkbookViews(
        custom_workbook_view=[
            CtCustomWorkbookView(
                name='Nathan Shomber - Personal View',
                guid='{65DF1570-0AD3-41CD-B168-21710110C642}',
                merge_interval=0,
                personal_view=True,
                maximized=True,
                x_window=1,
                y_window=1,
                window_width=825,
                window_height=550,
                active_sheet_id=3,
                show_comments=StComments.COMM_NONE
            ),
        ]
    )
)
