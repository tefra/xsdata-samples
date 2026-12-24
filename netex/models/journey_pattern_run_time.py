from __future__ import annotations

from dataclasses import dataclass, field

from .journey_pattern_run_time_versioned_child_structure import (
    JourneyPatternRunTimeVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPatternRunTime(JourneyPatternRunTimeVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
