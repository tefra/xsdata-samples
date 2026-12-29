from __future__ import annotations

from dataclasses import dataclass

from .journey_version_structure import JourneyVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyDummy(JourneyVersionStructure):
    """
    Dummy SERVICE JOURNEY Supertype.
    """

    class Meta:
        name = "ServiceJourney_Dummy"
        namespace = "http://www.netex.org.uk/netex"
