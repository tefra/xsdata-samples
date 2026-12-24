from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.availability_enum_1 import AvailabilityEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class AvailabilityEnum3:
    class Meta:
        name = "_AvailabilityEnum"

    value: AvailabilityEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
