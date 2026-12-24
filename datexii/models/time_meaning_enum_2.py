from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.time_meaning_enum_1 import TimeMeaningEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TimeMeaningEnum2:
    class Meta:
        name = "_TimeMeaningEnum"

    value: TimeMeaningEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
