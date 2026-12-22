from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class HireFacilityEnumeration(StrEnum):
    """
    Values for Hire Facility.
    """

    UNKNOWN = "unknown"
    CAR_HIRE = "carHire"
    MOTOR_CYCLE_HIRE = "motorCycleHire"
    CYCLE_HIRE = "cycleHire"
    TAXI = "taxi"
    RECREATION_DEVICE_HIRE = "recreationDeviceHire"
