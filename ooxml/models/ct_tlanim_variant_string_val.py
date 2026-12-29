from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlanimVariantStringVal:
    class Meta:
        name = "CT_TLAnimVariantStringVal"

    val: str = field(
        metadata={
            "type": "Attribute",
        }
    )
