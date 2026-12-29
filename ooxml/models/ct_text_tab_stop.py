from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_text_tab_align_type import StTextTabAlignType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextTabStop:
    class Meta:
        name = "CT_TextTabStop"

    pos: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    algn: StTextTabAlignType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
