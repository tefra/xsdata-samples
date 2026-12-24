from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.rate_availability_type_enum_2 import (
    RateAvailabilityTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RateAvailabilityTypeEnum4:
    class Meta:
        name = "_RateAvailabilityTypeEnum"

    value: RateAvailabilityTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
