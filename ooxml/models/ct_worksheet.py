from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_auto_filter import CtAutoFilter
from ooxml.models.ct_cell_watches import CtCellWatches
from ooxml.models.ct_cols import CtCols
from ooxml.models.ct_conditional_formatting import CtConditionalFormatting
from ooxml.models.ct_controls import CtControls
from ooxml.models.ct_custom_properties import CtCustomProperties
from ooxml.models.ct_custom_sheet_views import CtCustomSheetViews
from ooxml.models.ct_data_consolidate import CtDataConsolidate
from ooxml.models.ct_data_validations import CtDataValidations
from ooxml.models.ct_drawing_4 import CtDrawing4
from ooxml.models.ct_drawing_hf import CtDrawingHf
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_header_footer_3 import CtHeaderFooter3
from ooxml.models.ct_hyperlinks import CtHyperlinks
from ooxml.models.ct_ignored_errors import CtIgnoredErrors
from ooxml.models.ct_legacy_drawing import CtLegacyDrawing
from ooxml.models.ct_merge_cells import CtMergeCells
from ooxml.models.ct_ole_objects import CtOleObjects
from ooxml.models.ct_page_break import CtPageBreak
from ooxml.models.ct_page_margins_2 import CtPageMargins2
from ooxml.models.ct_page_setup_2 import CtPageSetup2
from ooxml.models.ct_phonetic_pr import CtPhoneticPr
from ooxml.models.ct_print_options import CtPrintOptions
from ooxml.models.ct_protected_ranges import CtProtectedRanges
from ooxml.models.ct_scenarios import CtScenarios
from ooxml.models.ct_sheet_background_picture import CtSheetBackgroundPicture
from ooxml.models.ct_sheet_calc_pr import CtSheetCalcPr
from ooxml.models.ct_sheet_data import CtSheetData
from ooxml.models.ct_sheet_dimension import CtSheetDimension
from ooxml.models.ct_sheet_format_pr import CtSheetFormatPr
from ooxml.models.ct_sheet_pr import CtSheetPr
from ooxml.models.ct_sheet_protection import CtSheetProtection
from ooxml.models.ct_sheet_views import CtSheetViews
from ooxml.models.ct_smart_tags_2 import CtSmartTags2
from ooxml.models.ct_sort_state import CtSortState
from ooxml.models.ct_table_parts import CtTableParts
from ooxml.models.ct_web_publish_items import CtWebPublishItems

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtWorksheet:
    class Meta:
        name = "CT_Worksheet"

    sheet_pr: CtSheetPr | None = field(
        default=None,
        metadata={
            "name": "sheetPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    dimension: CtSheetDimension | None = field(
        default=None,
        metadata={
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
    cols: list[CtCols] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sheet_data: CtSheetData = field(
        metadata={
            "name": "sheetData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    sheet_calc_pr: CtSheetCalcPr | None = field(
        default=None,
        metadata={
            "name": "sheetCalcPr",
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
    protected_ranges: CtProtectedRanges | None = field(
        default=None,
        metadata={
            "name": "protectedRanges",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    scenarios: CtScenarios | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    auto_filter: CtAutoFilter | None = field(
        default=None,
        metadata={
            "name": "autoFilter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sort_state: CtSortState | None = field(
        default=None,
        metadata={
            "name": "sortState",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    data_consolidate: CtDataConsolidate | None = field(
        default=None,
        metadata={
            "name": "dataConsolidate",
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
    merge_cells: CtMergeCells | None = field(
        default=None,
        metadata={
            "name": "mergeCells",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    phonetic_pr: CtPhoneticPr | None = field(
        default=None,
        metadata={
            "name": "phoneticPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    conditional_formatting: list[CtConditionalFormatting] = field(
        default_factory=list,
        metadata={
            "name": "conditionalFormatting",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    data_validations: CtDataValidations | None = field(
        default=None,
        metadata={
            "name": "dataValidations",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    hyperlinks: CtHyperlinks | None = field(
        default=None,
        metadata={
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
    row_breaks: CtPageBreak | None = field(
        default=None,
        metadata={
            "name": "rowBreaks",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    col_breaks: CtPageBreak | None = field(
        default=None,
        metadata={
            "name": "colBreaks",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    custom_properties: CtCustomProperties | None = field(
        default=None,
        metadata={
            "name": "customProperties",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    cell_watches: CtCellWatches | None = field(
        default=None,
        metadata={
            "name": "cellWatches",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ignored_errors: CtIgnoredErrors | None = field(
        default=None,
        metadata={
            "name": "ignoredErrors",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    smart_tags: CtSmartTags2 | None = field(
        default=None,
        metadata={
            "name": "smartTags",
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
    picture: CtSheetBackgroundPicture | None = field(
        default=None,
        metadata={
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
    web_publish_items: CtWebPublishItems | None = field(
        default=None,
        metadata={
            "name": "webPublishItems",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    table_parts: CtTableParts | None = field(
        default=None,
        metadata={
            "name": "tableParts",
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
