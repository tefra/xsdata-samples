from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.vehicle_to_grid_communication_type_enum_1 import (
    VehicleToGridCommunicationTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class VehicleToGridCommunicationTypeEnum3:
    class Meta:
        name = "_VehicleToGridCommunicationTypeEnum"

    value: VehicleToGridCommunicationTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
