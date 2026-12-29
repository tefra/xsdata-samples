from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_relative_rect import CtRelativeRect
from ooxml.models.st_path_shade_type import StPathShadeType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPathShadeProperties:
    class Meta:
        name = "CT_PathShadeProperties"

    fill_to_rect: CtRelativeRect | None = field(
        default=None,
        metadata={
            "name": "fillToRect",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    path: StPathShadeType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
