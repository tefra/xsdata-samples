from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.eu_vehicle_category_enum_1 import EuVehicleCategoryEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class EuVehicleCategoryEnum2:
    class Meta:
        name = "_EuVehicleCategoryEnum"

    value: EuVehicleCategoryEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
