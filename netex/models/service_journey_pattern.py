from __future__ import annotations

from dataclasses import dataclass, field

from .service_journey_pattern_version_structure import (
    ServiceJourneyPatternVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyPattern(ServiceJourneyPatternVersionStructure):
    """
    The JOURNEY PATTERN for a (passenger carrying) SERVICE JOURNEY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
