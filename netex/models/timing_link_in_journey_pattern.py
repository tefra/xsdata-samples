from __future__ import annotations

from dataclasses import dataclass, field

from .timing_link_in_journey_pattern_versioned_child_structure import (
    TimingLinkInJourneyPatternVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimingLinkInJourneyPattern(
    TimingLinkInJourneyPatternVersionedChildStructure
):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
