from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.service_facility_type_enum_2 import (
    ServiceFacilityTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class ServiceFacilityTypeEnum4:
    class Meta:
        name = "_ServiceFacilityTypeEnum"

    value: ServiceFacilityTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
