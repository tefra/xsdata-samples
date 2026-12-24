from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.charging_point_usage_type_enum_3 import (
    ChargingPointUsageTypeEnum3,
)
from datexii.models.connector_1 import Connector1
from datexii.models.electric_energy_mix import ElectricEnergyMix
from datexii.models.extension_type import ExtensionType
from datexii.models.refill_point_1 import RefillPoint1
from datexii.models.vehicle_space import VehicleSpace
from datexii.models.vehicle_to_grid_communication_type_enum_3 import (
    VehicleToGridCommunicationTypeEnum3,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ElectricChargingPoint1(RefillPoint1):
    class Meta:
        name = "ElectricChargingPoint"

    usage_type: list[ChargingPointUsageTypeEnum3] = field(
        default_factory=list,
        metadata={
            "name": "usageType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    vehicle_to_grid_communication_type: list[
        VehicleToGridCommunicationTypeEnum3
    ] = field(
        default_factory=list,
        metadata={
            "name": "vehicleToGridCommunicationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    available_voltage: list[float] = field(
        default_factory=list,
        metadata={
            "name": "availableVoltage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    available_charging_power: list[float] = field(
        default_factory=list,
        metadata={
            "name": "availableChargingPower",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    connector: list[Connector1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    electric_energy_mix: list[ElectricEnergyMix] = field(
        default_factory=list,
        metadata={
            "name": "electricEnergyMix",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    vehicle_space: list[VehicleSpace] = field(
        default_factory=list,
        metadata={
            "name": "vehicleSpace",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    electric_charging_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_electricChargingPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
