from __future__ import annotations

from dataclasses import dataclass

from .service_journey_ref_structure import ServiceJourneyRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyRef(ServiceJourneyRefStructure):
    """
    Reference to a SERVICE JOURNEY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
