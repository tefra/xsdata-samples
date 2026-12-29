from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_query_table_refresh import CtQueryTableRefresh
from ooxml.models.st_grow_shrink_type import StGrowShrinkType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtQueryTable:
    class Meta:
        name = "CT_QueryTable"

    query_table_refresh: CtQueryTableRefresh | None = field(
        default=None,
        metadata={
            "name": "queryTableRefresh",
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
    headers: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    row_numbers: bool = field(
        default=False,
        metadata={
            "name": "rowNumbers",
            "type": "Attribute",
        },
    )
    disable_refresh: bool = field(
        default=False,
        metadata={
            "name": "disableRefresh",
            "type": "Attribute",
        },
    )
    background_refresh: bool = field(
        default=True,
        metadata={
            "name": "backgroundRefresh",
            "type": "Attribute",
        },
    )
    first_background_refresh: bool = field(
        default=False,
        metadata={
            "name": "firstBackgroundRefresh",
            "type": "Attribute",
        },
    )
    refresh_on_load: bool = field(
        default=False,
        metadata={
            "name": "refreshOnLoad",
            "type": "Attribute",
        },
    )
    grow_shrink_type: StGrowShrinkType = field(
        default=StGrowShrinkType.INSERT_DELETE,
        metadata={
            "name": "growShrinkType",
            "type": "Attribute",
        },
    )
    fill_formulas: bool = field(
        default=False,
        metadata={
            "name": "fillFormulas",
            "type": "Attribute",
        },
    )
    remove_data_on_save: bool = field(
        default=False,
        metadata={
            "name": "removeDataOnSave",
            "type": "Attribute",
        },
    )
    disable_edit: bool = field(
        default=False,
        metadata={
            "name": "disableEdit",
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
    adjust_column_width: bool = field(
        default=True,
        metadata={
            "name": "adjustColumnWidth",
            "type": "Attribute",
        },
    )
    intermediate: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    connection_id: int = field(
        metadata={
            "name": "connectionId",
            "type": "Attribute",
        }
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
