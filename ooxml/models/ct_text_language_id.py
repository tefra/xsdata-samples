from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtTextLanguageId:
    class Meta:
        name = "CT_TextLanguageID"

    val: str = field(
        metadata={
            "type": "Attribute",
        }
    )
