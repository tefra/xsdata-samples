from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.availability_enum_2 import AvailabilityEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class AvailabilityEnum4:
    class Meta:
        name = "_AvailabilityEnum"

    value: AvailabilityEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
