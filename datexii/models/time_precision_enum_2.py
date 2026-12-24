from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.time_precision_enum_1 import TimePrecisionEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class TimePrecisionEnum2:
    class Meta:
        name = "_TimePrecisionEnum"

    value: TimePrecisionEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
