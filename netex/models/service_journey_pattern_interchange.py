from __future__ import annotations

from dataclasses import dataclass, field

from .service_journey_pattern_interchange_version_structure import (
    ServiceJourneyPatternInterchangeVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyPatternInterchange(
    ServiceJourneyPatternInterchangeVersionStructure
):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
