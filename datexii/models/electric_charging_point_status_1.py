from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.electric_energy_mix import ElectricEnergyMix
from datexii.models.extension_type import ExtensionType
from datexii.models.refill_point_status_1 import RefillPointStatus1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ElectricChargingPointStatus1(RefillPointStatus1):
    class Meta:
        name = "ElectricChargingPointStatus"

    remaining_charging_time: float | None = field(
        default=None,
        metadata={
            "name": "remainingChargingTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    current_voltage: float | None = field(
        default=None,
        metadata={
            "name": "currentVoltage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    current_charging_power: float | None = field(
        default=None,
        metadata={
            "name": "currentChargingPower",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    next_available_charging_slots: list[XmlDateTime] = field(
        default_factory=list,
        metadata={
            "name": "nextAvailableChargingSlots",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    electric_energy_mix_override: list[ElectricEnergyMix] = field(
        default_factory=list,
        metadata={
            "name": "electricEnergyMixOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    electric_charging_point_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_electricChargingPointStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
