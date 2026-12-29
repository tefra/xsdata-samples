from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtAlphaModulateFixedEffect:
    class Meta:
        name = "CT_AlphaModulateFixedEffect"

    amt: int | str = field(
        default="100%",
        metadata={
            "type": "Attribute",
        },
    )
