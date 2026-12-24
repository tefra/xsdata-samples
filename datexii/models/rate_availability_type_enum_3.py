from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.rate_availability_type_enum_1 import (
    RateAvailabilityTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RateAvailabilityTypeEnum3:
    class Meta:
        name = "_RateAvailabilityTypeEnum"

    value: RateAvailabilityTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
