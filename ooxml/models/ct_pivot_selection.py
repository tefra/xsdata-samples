from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pivot_area import CtPivotArea
from ooxml.models.st_axis import StAxis
from ooxml.models.st_pane import StPane

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotSelection:
    class Meta:
        name = "CT_PivotSelection"

    pivot_area: CtPivotArea = field(
        metadata={
            "name": "pivotArea",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    pane: StPane = field(
        default=StPane.TOP_LEFT,
        metadata={
            "type": "Attribute",
        },
    )
    show_header: bool = field(
        default=False,
        metadata={
            "name": "showHeader",
            "type": "Attribute",
        },
    )
    label: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    data: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    extendable: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    count: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    axis: StAxis | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dimension: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    start: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    min: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    max: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    active_row: int = field(
        default=0,
        metadata={
            "name": "activeRow",
            "type": "Attribute",
        },
    )
    active_col: int = field(
        default=0,
        metadata={
            "name": "activeCol",
            "type": "Attribute",
        },
    )
    previous_row: int = field(
        default=0,
        metadata={
            "name": "previousRow",
            "type": "Attribute",
        },
    )
    previous_col: int = field(
        default=0,
        metadata={
            "name": "previousCol",
            "type": "Attribute",
        },
    )
    click: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
