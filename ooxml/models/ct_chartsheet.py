from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_chartsheet_pr import CtChartsheetPr
from ooxml.models.ct_chartsheet_protection import CtChartsheetProtection
from ooxml.models.ct_chartsheet_views import CtChartsheetViews
from ooxml.models.ct_cs_page_setup import CtCsPageSetup
from ooxml.models.ct_custom_chartsheet_views import CtCustomChartsheetViews
from ooxml.models.ct_drawing_4 import CtDrawing4
from ooxml.models.ct_drawing_hf import CtDrawingHf
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_header_footer_3 import CtHeaderFooter3
from ooxml.models.ct_legacy_drawing import CtLegacyDrawing
from ooxml.models.ct_page_margins_2 import CtPageMargins2
from ooxml.models.ct_sheet_background_picture import CtSheetBackgroundPicture
from ooxml.models.ct_web_publish_items import CtWebPublishItems

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtChartsheet:
    class Meta:
        name = "CT_Chartsheet"

    sheet_pr: CtChartsheetPr | None = field(
        default=None,
        metadata={
            "name": "sheetPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sheet_views: CtChartsheetViews = field(
        metadata={
            "name": "sheetViews",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    sheet_protection: CtChartsheetProtection | None = field(
        default=None,
        metadata={
            "name": "sheetProtection",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    custom_sheet_views: CtCustomChartsheetViews | None = field(
        default=None,
        metadata={
            "name": "customSheetViews",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    page_margins: CtPageMargins2 | None = field(
        default=None,
        metadata={
            "name": "pageMargins",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    page_setup: CtCsPageSetup | None = field(
        default=None,
        metadata={
            "name": "pageSetup",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    header_footer: CtHeaderFooter3 | None = field(
        default=None,
        metadata={
            "name": "headerFooter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    drawing: CtDrawing4 = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    legacy_drawing: CtLegacyDrawing | None = field(
        default=None,
        metadata={
            "name": "legacyDrawing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    legacy_drawing_hf: CtLegacyDrawing | None = field(
        default=None,
        metadata={
            "name": "legacyDrawingHF",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    drawing_hf: CtDrawingHf | None = field(
        default=None,
        metadata={
            "name": "drawingHF",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    picture: CtSheetBackgroundPicture | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    web_publish_items: CtWebPublishItems | None = field(
        default=None,
        metadata={
            "name": "webPublishItems",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
