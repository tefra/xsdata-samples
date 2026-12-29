from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlbyHslColorTransform:
    class Meta:
        name = "CT_TLByHslColorTransform"

    h: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    s: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    l: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
