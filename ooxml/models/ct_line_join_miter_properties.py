from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtLineJoinMiterProperties:
    class Meta:
        name = "CT_LineJoinMiterProperties"

    lim: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
