from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.reservation_type_enum_2 import ReservationTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class ReservationTypeEnum4:
    class Meta:
        name = "_ReservationTypeEnum"

    value: ReservationTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
