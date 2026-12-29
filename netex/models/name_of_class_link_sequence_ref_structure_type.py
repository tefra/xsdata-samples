from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassLinkSequenceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    LinkSequence.
    """

    COMMON_SECTION = "CommonSection"
    DATED_SERVICE_JOURNEY = "DatedServiceJourney"
    DATED_SPECIAL_SERVICE = "DatedSpecialService"
    DATED_VEHICLE_JOURNEY = "DatedVehicleJourney"
    DEAD_RUN = "DeadRun"
    DEAD_RUN_JOURNEY_PATTERN = "DeadRunJourneyPattern"
    DECK_NAVIGATION_PATH = "DeckNavigationPath"
    FARE_SECTION = "FareSection"
    FLEXIBLE_ROUTE = "FlexibleRoute"
    GENERAL_SECTION = "GeneralSection"
    JOURNEY_PATTERN = "JourneyPattern"
    LINE_SECTION = "LineSection"
    NAVIGATION_PATH = "NavigationPath"
    NORMAL_DATED_VEHICLE_JOURNEY = "NormalDatedVehicleJourney"
    ROUTE = "Route"
    SERVICE_JOURNEY = "ServiceJourney"
    SERVICE_JOURNEY_PATTERN = "ServiceJourneyPattern"
    SERVICE_PATTERN = "ServicePattern"
    SINGLE_JOURNEY = "SingleJourney"
    SINGLE_JOURNEY_PATH = "SingleJourneyPath"
    SITE_NAVIGATION_PATH = "SiteNavigationPath"
    SPECIAL_SERVICE = "SpecialService"
    TEMPLATE_SERVICE_JOURNEY = "TemplateServiceJourney"
    TEMPLATE_VEHICLE_JOURNEY = "TemplateVehicleJourney"
    TIMING_PATTERN = "TimingPattern"
    VEHICLE_JOURNEY = "VehicleJourney"
