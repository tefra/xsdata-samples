from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMdxMemeberProp:
    class Meta:
        name = "CT_MdxMemeberProp"

    n: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    np: int = field(
        metadata={
            "type": "Attribute",
        }
    )
