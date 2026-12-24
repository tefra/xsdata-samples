from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.eu_special_purpose_vehicle_enum_1 import (
    EuSpecialPurposeVehicleEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class EuSpecialPurposeVehicleEnum2:
    class Meta:
        name = "_EuSpecialPurposeVehicleEnum"

    value: EuSpecialPurposeVehicleEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
