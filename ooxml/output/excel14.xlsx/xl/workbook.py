from ooxml.models.ct_book_view import CtBookView
from ooxml.models.ct_book_views import CtBookViews
from ooxml.models.ct_calc_pr import CtCalcPr
from ooxml.models.ct_extension_3 import CtExtension3
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_file_version import CtFileVersion
from ooxml.models.ct_sheet import CtSheet
from ooxml.models.ct_sheets import CtSheets
from ooxml.models.ct_workbook_pr import CtWorkbookPr
from ooxml.models.workbook import Workbook
from xsdata.formats.dataclass.models.generics import AnyElement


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
                x_window=480,
                y_window=120,
                window_width=27795,
                window_height=14370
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
    calc_pr=CtCalcPr(
        calc_id=144315
    ),
    ext_lst=CtExtensionList3(
        ext=[
            CtExtension3(
                any_element=AnyElement(
                    qname='{http://schemas.microsoft.com/office/spreadsheetml/2009/9/main}workbookPr',
                    text='',
                    attributes={
                        'discardImageEditData': '1',
                    }
                ),
                uri='{79F54976-1DA5-4618-B147-4CDE4B953A38}'
            ),
        ]
    )
)
