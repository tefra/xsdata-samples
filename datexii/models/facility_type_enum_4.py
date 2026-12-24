from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.facility_type_enum_1 import FacilityTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class FacilityTypeEnum4:
    class Meta:
        name = "_FacilityTypeEnum"

    value: FacilityTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
