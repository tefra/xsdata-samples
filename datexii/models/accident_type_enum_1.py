from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class AccidentTypeEnum1(StrEnum):
    ACCIDENT = "accident"
    ACCIDENT_INVOLVING_HAZARDOUS_MATERIALS = (
        "accidentInvolvingHazardousMaterials"
    )
    ACCIDENT_INVOLVING_HEAVY_LORRIES = "accidentInvolvingHeavyLorries"
    ACCIDENT_INVOLVING_MASS_TRANSIT_VEHICLE = (
        "accidentInvolvingMassTransitVehicle"
    )
    ACCIDENT_INVOLVING_PUBLIC_TRANSPORT = "accidentInvolvingPublicTransport"
    ACCIDENT_INVOLVING_RADIOACTIVE_MATERIAL = (
        "accidentInvolvingRadioactiveMaterial"
    )
    ACCIDENT_INVOLVING_TRAIN = "accidentInvolvingTrain"
    COLLISION = "collision"
    MULTIPLE_VEHICLE_ACCIDENT = "multipleVehicleAccident"
    SECONDARY_ACCIDENT = "secondaryAccident"
    SERIOUS_INJURY_OR_FATAL_ACCIDENT = "seriousInjuryOrFatalAccident"
    VEHICLE_STUCK_UNDER_BRIDGE = "vehicleStuckUnderBridge"
    OTHER = "other"
    EXTENDED = "_extended"
