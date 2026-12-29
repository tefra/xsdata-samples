from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtNumFmt1:
    class Meta:
        name = "CT_NumFmt"

    format_code: str = field(
        metadata={
            "name": "formatCode",
            "type": "Attribute",
        }
    )
    source_linked: bool | None = field(
        default=None,
        metadata={
            "name": "sourceLinked",
            "type": "Attribute",
        },
    )
