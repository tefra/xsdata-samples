from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_icon_set_type import StIconSetType
from ooxml.models.st_sort_by import StSortBy

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSortCondition:
    class Meta:
        name = "CT_SortCondition"

    descending: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    sort_by: StSortBy = field(
        default=StSortBy.VALUE,
        metadata={
            "name": "sortBy",
            "type": "Attribute",
        },
    )
    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    custom_list: str | None = field(
        default=None,
        metadata={
            "name": "customList",
            "type": "Attribute",
        },
    )
    dxf_id: int | None = field(
        default=None,
        metadata={
            "name": "dxfId",
            "type": "Attribute",
        },
    )
    icon_set: StIconSetType = field(
        default=StIconSetType.VALUE_3_ARROWS,
        metadata={
            "name": "iconSet",
            "type": "Attribute",
        },
    )
    icon_id: int | None = field(
        default=None,
        metadata={
            "name": "iconId",
            "type": "Attribute",
        },
    )
