from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class SmartRechargingServicesEnum1(StrEnum):
    REMOTE_MONITORING = "remoteMonitoring"
    POWER_OPTIMISATION_BY_USER = "powerOptimisationByUser"
    BIDIRECTIONAL_RECHARGING = "bidirectionalRecharging"
    PLUG_AND_CHARGE = "plugAndCharge"
    EXTENDED = "_extended"
