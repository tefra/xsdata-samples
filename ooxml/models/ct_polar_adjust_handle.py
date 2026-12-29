from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_adj_point2_d import CtAdjPoint2D

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPolarAdjustHandle:
    class Meta:
        name = "CT_PolarAdjustHandle"

    pos: CtAdjPoint2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    gd_ref_r: str | None = field(
        default=None,
        metadata={
            "name": "gdRefR",
            "type": "Attribute",
        },
    )
    min_r: int | str | None = field(
        default=None,
        metadata={
            "name": "minR",
            "type": "Attribute",
        },
    )
    max_r: int | str | None = field(
        default=None,
        metadata={
            "name": "maxR",
            "type": "Attribute",
        },
    )
    gd_ref_ang: str | None = field(
        default=None,
        metadata={
            "name": "gdRefAng",
            "type": "Attribute",
        },
    )
    min_ang: int | str | None = field(
        default=None,
        metadata={
            "name": "minAng",
            "type": "Attribute",
        },
    )
    max_ang: int | str | None = field(
        default=None,
        metadata={
            "name": "maxAng",
            "type": "Attribute",
        },
    )
