from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleJourneyRefStructureType(StrEnum):
    DATED_VEHICLE_JOURNEY = "DatedVehicleJourney"
    DEAD_RUN = "DeadRun"
    NORMAL_DATED_VEHICLE_JOURNEY = "NormalDatedVehicleJourney"
    VEHICLE_JOURNEY = "VehicleJourney"
