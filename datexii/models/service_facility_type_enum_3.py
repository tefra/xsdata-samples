from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.service_facility_type_enum_1 import (
    ServiceFacilityTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class ServiceFacilityTypeEnum3:
    class Meta:
        name = "_ServiceFacilityTypeEnum"

    value: ServiceFacilityTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
