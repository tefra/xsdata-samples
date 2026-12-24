from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.reservation_type_enum_1 import ReservationTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class ReservationTypeEnum3:
    class Meta:
        name = "_ReservationTypeEnum"

    value: ReservationTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
