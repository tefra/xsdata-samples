from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_highlight_color import StHighlightColor

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtHighlight:
    class Meta:
        name = "CT_Highlight"

    val: StHighlightColor = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
