from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.refill_point_status_2 import RefillPointStatus2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class ElectricChargingPointStatus2(RefillPointStatus2):
    class Meta:
        name = "ElectricChargingPointStatus"

    remaining_charging_time: float | None = field(
        default=None,
        metadata={
            "name": "remainingChargingTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    current_voltage: float | None = field(
        default=None,
        metadata={
            "name": "currentVoltage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    current_charging_power: float | None = field(
        default=None,
        metadata={
            "name": "currentChargingPower",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    next_available_charging_slots: list[XmlDateTime] = field(
        default_factory=list,
        metadata={
            "name": "nextAvailableChargingSlots",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    electric_charging_point_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_electricChargingPointStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
