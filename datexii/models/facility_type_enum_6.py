from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.facility_type_enum_3 import FacilityTypeEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class FacilityTypeEnum6:
    class Meta:
        name = "_FacilityTypeEnum"

    value: FacilityTypeEnum3 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
