from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SelfDriveSubmodeEnumeration(StrEnum):
    """
    Values for SelfDrive MODEs of TRANSPORT: TPEG pti_table_12.

    Attributes:
        UNKNOWN:
        UNDEFINED:
        HIRE_SCOOTER: Rental scooter (small wheeled low platform
            vehicles - includes push scooters, electric scooters,
            skateboards, Segways, etc). +v1.2.2
        HIRE_CYCLE: Rental cycle (bicycle, tandem, tricycle, pedal or
            electric; use SimpleVehicleType / VehicleCategory to specify
            exact model. Includes pedal cycles, electric bikes, hybrids,
            etc). +v1.2.2
        HIRE_MOTORBIKE: Rental motorcycle (moped, velo, motorbike,
            quadbike, etc ; use SimpleVehicleType / VehicleCategory to
            specify exact model. +v1.2.2
        HIRE_CAR: Rental car - includes all sizes (small, mini, medium,
            large, etc.).
        HIRE_VAN: Rental van - includes all categories of small to large
            minivan, minibus and transporter.
        OWN_SCOOTER: Own scooter (small wheeled low platform vehicles -
            includes push scooters, electric scooters, skateboards,
            Segways, etc.). +v1.2.2
        OWN_CYCLE: Own cycle (bicycle, tandem, tricycle, pedal or
            electric; use SimpleVehicleType / VehicleCategory to specify
            exact model. Includes push scooters, electric scooters,
            skateboards, Segways, etc.). +v1.2.2
        OWN_MOTORBIKE: Own motorcycle (moped, velo, motorbike, quadbike,
            etc.; use SimpleVehicleType / VehicleCategory to specify
            exact model. +v1.2.2
        OWN_CAR: Own car. Includes all sizes (small, mini, medium,
            large, etc.). +v1.2.2
        OWN_VAN: Own van - includes all categories of small to large
            minivan, minibus and transporter. +v1.2.2
        ALL_HIRE_VEHICLES:
        ALL_VEHICLES: Hire and own vehicles. +v1.2.2
    """

    UNKNOWN = "unknown"
    UNDEFINED = "undefined"
    HIRE_SCOOTER = "hireScooter"
    HIRE_CYCLE = "hireCycle"
    HIRE_MOTORBIKE = "hireMotorbike"
    HIRE_CAR = "hireCar"
    HIRE_VAN = "hireVan"
    OWN_SCOOTER = "ownScooter"
    OWN_CYCLE = "ownCycle"
    OWN_MOTORBIKE = "ownMotorbike"
    OWN_CAR = "ownCar"
    OWN_VAN = "ownVan"
    ALL_HIRE_VEHICLES = "allHireVehicles"
    ALL_VEHICLES = "allVehicles"
