from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.diesel_vehicle_type_enum_1 import DieselVehicleTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class DieselVehicleTypeEnum2:
    class Meta:
        name = "_DieselVehicleTypeEnum"

    value: DieselVehicleTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
