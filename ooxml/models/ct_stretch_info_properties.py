from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_relative_rect import CtRelativeRect

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtStretchInfoProperties:
    class Meta:
        name = "CT_StretchInfoProperties"

    fill_rect: CtRelativeRect | None = field(
        default=None,
        metadata={
            "name": "fillRect",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
