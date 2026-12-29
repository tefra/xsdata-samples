from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_controls import CtControls
from ooxml.models.ct_custom_sheet_views import CtCustomSheetViews
from ooxml.models.ct_drawing_4 import CtDrawing4
from ooxml.models.ct_drawing_hf import CtDrawingHf
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_header_footer_3 import CtHeaderFooter3
from ooxml.models.ct_legacy_drawing import CtLegacyDrawing
from ooxml.models.ct_ole_objects import CtOleObjects
from ooxml.models.ct_page_margins_2 import CtPageMargins2
from ooxml.models.ct_page_setup_2 import CtPageSetup2
from ooxml.models.ct_print_options import CtPrintOptions
from ooxml.models.ct_sheet_format_pr import CtSheetFormatPr
from ooxml.models.ct_sheet_pr import CtSheetPr
from ooxml.models.ct_sheet_protection import CtSheetProtection
from ooxml.models.ct_sheet_views import CtSheetViews

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDialogsheet:
    class Meta:
        name = "CT_Dialogsheet"

    sheet_pr: CtSheetPr | None = field(
        default=None,
        metadata={
            "name": "sheetPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sheet_views: CtSheetViews | None = field(
        default=None,
        metadata={
            "name": "sheetViews",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sheet_format_pr: CtSheetFormatPr | None = field(
        default=None,
        metadata={
            "name": "sheetFormatPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sheet_protection: CtSheetProtection | None = field(
        default=None,
        metadata={
            "name": "sheetProtection",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    custom_sheet_views: CtCustomSheetViews | None = field(
        default=None,
        metadata={
            "name": "customSheetViews",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    print_options: CtPrintOptions | None = field(
        default=None,
        metadata={
            "name": "printOptions",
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
    page_setup: CtPageSetup2 | None = field(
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
    drawing: CtDrawing4 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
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
    ole_objects: CtOleObjects | None = field(
        default=None,
        metadata={
            "name": "oleObjects",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    controls: CtControls | None = field(
        default=None,
        metadata={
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
