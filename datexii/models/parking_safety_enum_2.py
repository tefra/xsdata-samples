from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_safety_enum_1 import ParkingSafetyEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingSafetyEnum2:
    class Meta:
        name = "_ParkingSafetyEnum"

    value: ParkingSafetyEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
