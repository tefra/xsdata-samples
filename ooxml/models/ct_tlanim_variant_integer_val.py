from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlanimVariantIntegerVal:
    class Meta:
        name = "CT_TLAnimVariantIntegerVal"

    val: int = field(
        metadata={
            "type": "Attribute",
        }
    )
