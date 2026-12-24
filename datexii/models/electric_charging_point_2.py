from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.charging_mode_enum_4 import ChargingModeEnum4
from datexii.models.charging_point_usage_type_enum_4 import (
    ChargingPointUsageTypeEnum4,
)
from datexii.models.connector_2 import Connector2
from datexii.models.current_type_enum_2 import CurrentTypeEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.refill_point_2 import RefillPoint2
from datexii.models.smart_recharging_services_enum_2 import (
    SmartRechargingServicesEnum2,
)
from datexii.models.vehicle_to_grid_communication_type_enum_4 import (
    VehicleToGridCommunicationTypeEnum4,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class ElectricChargingPoint2(RefillPoint2):
    class Meta:
        name = "ElectricChargingPoint"

    current_type: CurrentTypeEnum2 = field(
        metadata={
            "name": "currentType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    usage_type: list[ChargingPointUsageTypeEnum4] = field(
        default_factory=list,
        metadata={
            "name": "usageType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    vehicle_to_grid_communication_type: list[
        VehicleToGridCommunicationTypeEnum4
    ] = field(
        default_factory=list,
        metadata={
            "name": "vehicleToGridCommunicationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    number_of_connectors: int | None = field(
        default=None,
        metadata={
            "name": "numberOfConnectors",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    available_voltage: list[float] = field(
        default_factory=list,
        metadata={
            "name": "availableVoltage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    available_charging_power: list[float] = field(
        default_factory=list,
        metadata={
            "name": "availableChargingPower",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    charging_mode: ChargingModeEnum4 | None = field(
        default=None,
        metadata={
            "name": "chargingMode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    smart_recharging_services: list[SmartRechargingServicesEnum2] = field(
        default_factory=list,
        metadata={
            "name": "smartRechargingServices",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    other_smart_recharging_services: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "otherSmartRechargingServices",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    connector: list[Connector2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    electric_charging_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_electricChargingPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
