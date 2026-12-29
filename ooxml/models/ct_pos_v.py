from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_align_v import StAlignV
from ooxml.models.st_rel_from_v import StRelFromV

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtPosV:
    class Meta:
        name = "CT_PosV"

    align_or_pos_offset: StAlignV | int = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "align",
                    "type": StAlignV,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
                {
                    "name": "posOffset",
                    "type": int,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
            ),
        }
    )
    relative_from: StRelFromV = field(
        metadata={
            "name": "relativeFrom",
            "type": "Attribute",
        }
    )
