from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_chart_formats import CtChartFormats
from ooxml.models.ct_col_fields import CtColFields
from ooxml.models.ct_col_hierarchies_usage import CtColHierarchiesUsage
from ooxml.models.ct_col_items import CtColItems
from ooxml.models.ct_conditional_formats import CtConditionalFormats
from ooxml.models.ct_data_fields import CtDataFields
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_formats import CtFormats
from ooxml.models.ct_location import CtLocation
from ooxml.models.ct_page_fields import CtPageFields
from ooxml.models.ct_pivot_fields import CtPivotFields
from ooxml.models.ct_pivot_filters import CtPivotFilters
from ooxml.models.ct_pivot_hierarchies import CtPivotHierarchies
from ooxml.models.ct_pivot_table_style import CtPivotTableStyle
from ooxml.models.ct_row_fields import CtRowFields
from ooxml.models.ct_row_hierarchies_usage import CtRowHierarchiesUsage
from ooxml.models.ct_row_items import CtRowItems

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotTableDefinition:
    class Meta:
        name = "CT_pivotTableDefinition"

    location: CtLocation = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    pivot_fields: CtPivotFields | None = field(
        default=None,
        metadata={
            "name": "pivotFields",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    row_fields: CtRowFields | None = field(
        default=None,
        metadata={
            "name": "rowFields",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    row_items: CtRowItems | None = field(
        default=None,
        metadata={
            "name": "rowItems",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    col_fields: CtColFields | None = field(
        default=None,
        metadata={
            "name": "colFields",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    col_items: CtColItems | None = field(
        default=None,
        metadata={
            "name": "colItems",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    page_fields: CtPageFields | None = field(
        default=None,
        metadata={
            "name": "pageFields",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    data_fields: CtDataFields | None = field(
        default=None,
        metadata={
            "name": "dataFields",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    formats: CtFormats | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    conditional_formats: CtConditionalFormats | None = field(
        default=None,
        metadata={
            "name": "conditionalFormats",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    chart_formats: CtChartFormats | None = field(
        default=None,
        metadata={
            "name": "chartFormats",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    pivot_hierarchies: CtPivotHierarchies | None = field(
        default=None,
        metadata={
            "name": "pivotHierarchies",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    pivot_table_style_info: CtPivotTableStyle | None = field(
        default=None,
        metadata={
            "name": "pivotTableStyleInfo",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    filters: CtPivotFilters | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    row_hierarchies_usage: CtRowHierarchiesUsage | None = field(
        default=None,
        metadata={
            "name": "rowHierarchiesUsage",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    col_hierarchies_usage: CtColHierarchiesUsage | None = field(
        default=None,
        metadata={
            "name": "colHierarchiesUsage",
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
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    cache_id: int = field(
        metadata={
            "name": "cacheId",
            "type": "Attribute",
        }
    )
    data_on_rows: bool = field(
        default=False,
        metadata={
            "name": "dataOnRows",
            "type": "Attribute",
        },
    )
    data_position: int | None = field(
        default=None,
        metadata={
            "name": "dataPosition",
            "type": "Attribute",
        },
    )
    auto_format_id: int | None = field(
        default=None,
        metadata={
            "name": "autoFormatId",
            "type": "Attribute",
        },
    )
    apply_number_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyNumberFormats",
            "type": "Attribute",
        },
    )
    apply_border_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyBorderFormats",
            "type": "Attribute",
        },
    )
    apply_font_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyFontFormats",
            "type": "Attribute",
        },
    )
    apply_pattern_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyPatternFormats",
            "type": "Attribute",
        },
    )
    apply_alignment_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyAlignmentFormats",
            "type": "Attribute",
        },
    )
    apply_width_height_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyWidthHeightFormats",
            "type": "Attribute",
        },
    )
    data_caption: str = field(
        metadata={
            "name": "dataCaption",
            "type": "Attribute",
        }
    )
    grand_total_caption: str | None = field(
        default=None,
        metadata={
            "name": "grandTotalCaption",
            "type": "Attribute",
        },
    )
    error_caption: str | None = field(
        default=None,
        metadata={
            "name": "errorCaption",
            "type": "Attribute",
        },
    )
    show_error: bool = field(
        default=False,
        metadata={
            "name": "showError",
            "type": "Attribute",
        },
    )
    missing_caption: str | None = field(
        default=None,
        metadata={
            "name": "missingCaption",
            "type": "Attribute",
        },
    )
    show_missing: bool = field(
        default=True,
        metadata={
            "name": "showMissing",
            "type": "Attribute",
        },
    )
    page_style: str | None = field(
        default=None,
        metadata={
            "name": "pageStyle",
            "type": "Attribute",
        },
    )
    pivot_table_style: str | None = field(
        default=None,
        metadata={
            "name": "pivotTableStyle",
            "type": "Attribute",
        },
    )
    vacated_style: str | None = field(
        default=None,
        metadata={
            "name": "vacatedStyle",
            "type": "Attribute",
        },
    )
    tag: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    updated_version: int = field(
        default=0,
        metadata={
            "name": "updatedVersion",
            "type": "Attribute",
        },
    )
    min_refreshable_version: int = field(
        default=0,
        metadata={
            "name": "minRefreshableVersion",
            "type": "Attribute",
        },
    )
    asterisk_totals: bool = field(
        default=False,
        metadata={
            "name": "asteriskTotals",
            "type": "Attribute",
        },
    )
    show_items: bool = field(
        default=True,
        metadata={
            "name": "showItems",
            "type": "Attribute",
        },
    )
    edit_data: bool = field(
        default=False,
        metadata={
            "name": "editData",
            "type": "Attribute",
        },
    )
    disable_field_list: bool = field(
        default=False,
        metadata={
            "name": "disableFieldList",
            "type": "Attribute",
        },
    )
    show_calc_mbrs: bool = field(
        default=True,
        metadata={
            "name": "showCalcMbrs",
            "type": "Attribute",
        },
    )
    visual_totals: bool = field(
        default=True,
        metadata={
            "name": "visualTotals",
            "type": "Attribute",
        },
    )
    show_multiple_label: bool = field(
        default=True,
        metadata={
            "name": "showMultipleLabel",
            "type": "Attribute",
        },
    )
    show_data_drop_down: bool = field(
        default=True,
        metadata={
            "name": "showDataDropDown",
            "type": "Attribute",
        },
    )
    show_drill: bool = field(
        default=True,
        metadata={
            "name": "showDrill",
            "type": "Attribute",
        },
    )
    print_drill: bool = field(
        default=False,
        metadata={
            "name": "printDrill",
            "type": "Attribute",
        },
    )
    show_member_property_tips: bool = field(
        default=True,
        metadata={
            "name": "showMemberPropertyTips",
            "type": "Attribute",
        },
    )
    show_data_tips: bool = field(
        default=True,
        metadata={
            "name": "showDataTips",
            "type": "Attribute",
        },
    )
    enable_wizard: bool = field(
        default=True,
        metadata={
            "name": "enableWizard",
            "type": "Attribute",
        },
    )
    enable_drill: bool = field(
        default=True,
        metadata={
            "name": "enableDrill",
            "type": "Attribute",
        },
    )
    enable_field_properties: bool = field(
        default=True,
        metadata={
            "name": "enableFieldProperties",
            "type": "Attribute",
        },
    )
    preserve_formatting: bool = field(
        default=True,
        metadata={
            "name": "preserveFormatting",
            "type": "Attribute",
        },
    )
    use_auto_formatting: bool = field(
        default=False,
        metadata={
            "name": "useAutoFormatting",
            "type": "Attribute",
        },
    )
    page_wrap: int = field(
        default=0,
        metadata={
            "name": "pageWrap",
            "type": "Attribute",
        },
    )
    page_over_then_down: bool = field(
        default=False,
        metadata={
            "name": "pageOverThenDown",
            "type": "Attribute",
        },
    )
    subtotal_hidden_items: bool = field(
        default=False,
        metadata={
            "name": "subtotalHiddenItems",
            "type": "Attribute",
        },
    )
    row_grand_totals: bool = field(
        default=True,
        metadata={
            "name": "rowGrandTotals",
            "type": "Attribute",
        },
    )
    col_grand_totals: bool = field(
        default=True,
        metadata={
            "name": "colGrandTotals",
            "type": "Attribute",
        },
    )
    field_print_titles: bool = field(
        default=False,
        metadata={
            "name": "fieldPrintTitles",
            "type": "Attribute",
        },
    )
    item_print_titles: bool = field(
        default=False,
        metadata={
            "name": "itemPrintTitles",
            "type": "Attribute",
        },
    )
    merge_item: bool = field(
        default=False,
        metadata={
            "name": "mergeItem",
            "type": "Attribute",
        },
    )
    show_drop_zones: bool = field(
        default=True,
        metadata={
            "name": "showDropZones",
            "type": "Attribute",
        },
    )
    created_version: int = field(
        default=0,
        metadata={
            "name": "createdVersion",
            "type": "Attribute",
        },
    )
    indent: int = field(
        default=1,
        metadata={
            "type": "Attribute",
        },
    )
    show_empty_row: bool = field(
        default=False,
        metadata={
            "name": "showEmptyRow",
            "type": "Attribute",
        },
    )
    show_empty_col: bool = field(
        default=False,
        metadata={
            "name": "showEmptyCol",
            "type": "Attribute",
        },
    )
    show_headers: bool = field(
        default=True,
        metadata={
            "name": "showHeaders",
            "type": "Attribute",
        },
    )
    compact: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    outline: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    outline_data: bool = field(
        default=False,
        metadata={
            "name": "outlineData",
            "type": "Attribute",
        },
    )
    compact_data: bool = field(
        default=True,
        metadata={
            "name": "compactData",
            "type": "Attribute",
        },
    )
    published: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    grid_drop_zones: bool = field(
        default=False,
        metadata={
            "name": "gridDropZones",
            "type": "Attribute",
        },
    )
    immersive: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    multiple_field_filters: bool = field(
        default=True,
        metadata={
            "name": "multipleFieldFilters",
            "type": "Attribute",
        },
    )
    chart_format: int = field(
        default=0,
        metadata={
            "name": "chartFormat",
            "type": "Attribute",
        },
    )
    row_header_caption: str | None = field(
        default=None,
        metadata={
            "name": "rowHeaderCaption",
            "type": "Attribute",
        },
    )
    col_header_caption: str | None = field(
        default=None,
        metadata={
            "name": "colHeaderCaption",
            "type": "Attribute",
        },
    )
    field_list_sort_ascending: bool = field(
        default=False,
        metadata={
            "name": "fieldListSortAscending",
            "type": "Attribute",
        },
    )
    mdx_subqueries: bool = field(
        default=False,
        metadata={
            "name": "mdxSubqueries",
            "type": "Attribute",
        },
    )
    custom_list_sort: bool = field(
        default=True,
        metadata={
            "name": "customListSort",
            "type": "Attribute",
        },
    )
