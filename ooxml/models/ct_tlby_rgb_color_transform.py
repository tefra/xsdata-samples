from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlbyRgbColorTransform:
    class Meta:
        name = "CT_TLByRgbColorTransform"

    r: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    g: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    b: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
