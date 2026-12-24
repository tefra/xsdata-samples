from __future__ import annotations

from dataclasses import dataclass, field

from .journey_pattern_wait_time_versioned_child_structure import (
    JourneyPatternWaitTimeVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPatternWaitTime(JourneyPatternWaitTimeVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
