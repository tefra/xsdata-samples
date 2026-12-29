from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_pivot_area_references import CtPivotAreaReferences
from ooxml.models.st_axis import StAxis
from ooxml.models.st_pivot_area_type import StPivotAreaType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotArea:
    class Meta:
        name = "CT_PivotArea"

    references: CtPivotAreaReferences | None = field(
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
    field_value: int | None = field(
        default=None,
        metadata={
            "name": "field",
            "type": "Attribute",
        },
    )
    type_value: StPivotAreaType = field(
        default=StPivotAreaType.NORMAL,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    data_only: bool = field(
        default=True,
        metadata={
            "name": "dataOnly",
            "type": "Attribute",
        },
    )
    label_only: bool = field(
        default=False,
        metadata={
            "name": "labelOnly",
            "type": "Attribute",
        },
    )
    grand_row: bool = field(
        default=False,
        metadata={
            "name": "grandRow",
            "type": "Attribute",
        },
    )
    grand_col: bool = field(
        default=False,
        metadata={
            "name": "grandCol",
            "type": "Attribute",
        },
    )
    cache_index: bool = field(
        default=False,
        metadata={
            "name": "cacheIndex",
            "type": "Attribute",
        },
    )
    outline: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    offset: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    collapsed_levels_are_subtotals: bool = field(
        default=False,
        metadata={
            "name": "collapsedLevelsAreSubtotals",
            "type": "Attribute",
        },
    )
    axis: StAxis | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    field_position: int | None = field(
        default=None,
        metadata={
            "name": "fieldPosition",
            "type": "Attribute",
        },
    )
