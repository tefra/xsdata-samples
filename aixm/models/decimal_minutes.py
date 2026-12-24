from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DecimalMinutes:
    class Meta:
        name = "decimalMinutes"
        namespace = "http://www.opengis.net/gml/3.2"

    value: Decimal = field(
        metadata={
            "min_inclusive": Decimal("0.00"),
            "max_exclusive": Decimal("60.00"),
        }
    )
