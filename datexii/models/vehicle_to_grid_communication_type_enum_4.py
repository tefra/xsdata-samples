from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.vehicle_to_grid_communication_type_enum_2 import (
    VehicleToGridCommunicationTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class VehicleToGridCommunicationTypeEnum4:
    class Meta:
        name = "_VehicleToGridCommunicationTypeEnum"

    value: VehicleToGridCommunicationTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
