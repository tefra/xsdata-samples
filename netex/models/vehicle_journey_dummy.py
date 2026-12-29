from __future__ import annotations

from dataclasses import dataclass

from .journey_version_structure import JourneyVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneyDummy(JourneyVersionStructure):
    """
    Dummy VEHICLE JOURNEY supertype.
    """

    class Meta:
        name = "VehicleJourney_Dummy"
        namespace = "http://www.netex.org.uk/netex"
