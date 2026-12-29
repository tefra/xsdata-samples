from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassServiceJourneyRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ServiceJourney.
    """

    DATED_SERVICE_JOURNEY = "DatedServiceJourney"
    SERVICE_JOURNEY = "ServiceJourney"
    TEMPLATE_SERVICE_JOURNEY = "TemplateServiceJourney"
