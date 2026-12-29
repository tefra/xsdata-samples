from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_adj_point2_d import CtAdjPoint2D

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtXyadjustHandle:
    class Meta:
        name = "CT_XYAdjustHandle"

    pos: CtAdjPoint2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    gd_ref_x: str | None = field(
        default=None,
        metadata={
            "name": "gdRefX",
            "type": "Attribute",
        },
    )
    min_x: int | str | None = field(
        default=None,
        metadata={
            "name": "minX",
            "type": "Attribute",
        },
    )
    max_x: int | str | None = field(
        default=None,
        metadata={
            "name": "maxX",
            "type": "Attribute",
        },
    )
    gd_ref_y: str | None = field(
        default=None,
        metadata={
            "name": "gdRefY",
            "type": "Attribute",
        },
    )
    min_y: int | str | None = field(
        default=None,
        metadata={
            "name": "minY",
            "type": "Attribute",
        },
    )
    max_y: int | str | None = field(
        default=None,
        metadata={
            "name": "maxY",
            "type": "Attribute",
        },
    )
