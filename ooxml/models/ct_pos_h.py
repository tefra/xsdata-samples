from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_align_h import StAlignH
from ooxml.models.st_rel_from_h import StRelFromH

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtPosH:
    class Meta:
        name = "CT_PosH"

    align_or_pos_offset: StAlignH | int = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "align",
                    "type": StAlignH,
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
    relative_from: StRelFromH = field(
        metadata={
            "name": "relativeFrom",
            "type": "Attribute",
        }
    )
