from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class HireFacilityEnumeration(StrEnum):
    """
    Allowed values for Hire Facility.

    Attributes:
        UNKNOWN:
        SCOOTER_HIRE: +v1.2.2
        VEHICLE_HIRE: +v1.2.2
        CAR_HIRE:
        MOTOR_CYCLE_HIRE:
        CYCLE_HIRE:
        TAXI:
        BOAT_HIRE: +v1.2.2
        RECREATION_DEVICE_HIRE:
        OTHER: +v1.2.2
    """

    UNKNOWN = "unknown"
    SCOOTER_HIRE = "scooterHire"
    VEHICLE_HIRE = "vehicleHire"
    CAR_HIRE = "carHire"
    MOTOR_CYCLE_HIRE = "motorCycleHire"
    CYCLE_HIRE = "cycleHire"
    TAXI = "taxi"
    BOAT_HIRE = "boatHire"
    RECREATION_DEVICE_HIRE = "recreationDeviceHire"
    OTHER = "other"
