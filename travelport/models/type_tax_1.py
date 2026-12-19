from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.travelport.com/schema/common_v52_0"


@dataclass(kw_only=True)
class TypeTax1:
    class Meta:
        name = "typeTax"

    amount: str | None = field(
        default=None,
        metadata={
            "name": "Amount",
            "type": "Attribute",
        },
    )
    code: str | None = field(
        default=None,
        metadata={
            "name": "Code",
            "type": "Attribute",
        },
    )
