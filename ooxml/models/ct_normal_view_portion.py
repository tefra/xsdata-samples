from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtNormalViewPortion:
    class Meta:
        name = "CT_NormalViewPortion"

    sz: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    auto_adjust: bool = field(
        default=True,
        metadata={
            "name": "autoAdjust",
            "type": "Attribute",
        },
    )
