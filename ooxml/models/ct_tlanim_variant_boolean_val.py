from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlanimVariantBooleanVal:
    class Meta:
        name = "CT_TLAnimVariantBooleanVal"

    val: bool = field(
        metadata={
            "type": "Attribute",
        }
    )
