from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextBulletSizePercent:
    class Meta:
        name = "CT_TextBulletSizePercent"

    val: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:0*((2[5-9])|([3-9][0-9])|([1-3][0-9][0-9])|400)%)$",
        }
    )
