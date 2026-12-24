from __future__ import annotations

from dataclasses import dataclass, field

from .rhythmical_journey_group_version_structure import (
    RhythmicalJourneyGroupVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RhythmicalJourneyGroup(RhythmicalJourneyGroupVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
