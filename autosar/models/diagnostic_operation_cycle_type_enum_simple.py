from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticOperationCycleTypeEnumSimple(StrEnum):
    """
    :cvar IGNITION: Ignition ON / OFF cycle
    :cvar OBD_DRIVING_CYCLE: OBD Driving cycle
    :cvar OTHER: further operation cycle
    :cvar POWER: Power ON / OFF cycle
    :cvar PROPULSION_SYSTEM_ACTIVE: Zero Emission Vehicle Propulsion
        System Active operation cycle
    :cvar TIME: Time based operation cycle
    :cvar WARMUP: OBD Warm up cycle
    """

    IGNITION = "IGNITION"
    OBD_DRIVING_CYCLE = "OBD-DRIVING-CYCLE"
    OTHER = "OTHER"
    POWER = "POWER"
    PROPULSION_SYSTEM_ACTIVE = "PROPULSION-SYSTEM-ACTIVE"
    TIME = "TIME"
    WARMUP = "WARMUP"
