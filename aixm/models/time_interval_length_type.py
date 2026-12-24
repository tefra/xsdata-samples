from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from aixm.models.time_unit_type_value import TimeUnitTypeValue

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TimeIntervalLengthType:
    value: Decimal = field()
    unit: str | TimeUnitTypeValue = field(
        metadata={
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        }
    )
    radix: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    factor: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
