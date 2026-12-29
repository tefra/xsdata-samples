from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleJourneyRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleJourney.
    """

    DATED_VEHICLE_JOURNEY = "DatedVehicleJourney"
    DEAD_RUN = "DeadRun"
    NORMAL_DATED_VEHICLE_JOURNEY = "NormalDatedVehicleJourney"
    VEHICLE_JOURNEY = "VehicleJourney"
