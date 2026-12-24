from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.facility_type_enum_2 import FacilityTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class FacilityTypeEnum5:
    class Meta:
        name = "_FacilityTypeEnum"

    value: FacilityTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
