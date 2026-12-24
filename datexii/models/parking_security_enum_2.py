from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_security_enum_1 import ParkingSecurityEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingSecurityEnum2:
    class Meta:
        name = "_ParkingSecurityEnum"

    value: ParkingSecurityEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
