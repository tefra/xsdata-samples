from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_supervision_enum_1 import ParkingSupervisionEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingSupervisionEnum2:
    class Meta:
        name = "_ParkingSupervisionEnum"

    value: ParkingSupervisionEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
