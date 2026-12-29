from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.anchor import Anchor
from ooxml.models.inline import Inline

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDrawing3:
    class Meta:
        name = "CT_Drawing"

    anchor_or_inline: list[Anchor | Inline] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "anchor",
                    "type": Anchor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
                {
                    "name": "inline",
                    "type": Inline,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
            ),
        },
    )
