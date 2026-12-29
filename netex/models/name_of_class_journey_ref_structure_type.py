from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassJourneyRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Journey.
    """

    DATED_SERVICE_JOURNEY = "DatedServiceJourney"
    DATED_SPECIAL_SERVICE = "DatedSpecialService"
    DATED_VEHICLE_JOURNEY = "DatedVehicleJourney"
    DEAD_RUN = "DeadRun"
    NORMAL_DATED_VEHICLE_JOURNEY = "NormalDatedVehicleJourney"
    SERVICE_JOURNEY = "ServiceJourney"
    SINGLE_JOURNEY = "SingleJourney"
    SPECIAL_SERVICE = "SpecialService"
    TEMPLATE_SERVICE_JOURNEY = "TemplateServiceJourney"
    TEMPLATE_VEHICLE_JOURNEY = "TemplateVehicleJourney"
    VEHICLE_JOURNEY = "VehicleJourney"
