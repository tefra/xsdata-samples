from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class UnlimitedIntegerType:
    class Meta:
        name = "UnlimitedInteger_Type"

    value: int = field()
    is_infinite: bool | None = field(
        default=None,
        metadata={
            "name": "isInfinite",
            "type": "Attribute",
        },
    )
