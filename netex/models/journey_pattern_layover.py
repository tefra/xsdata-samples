from __future__ import annotations

from dataclasses import dataclass, field

from .journey_pattern_layover_structure import JourneyPatternLayoverStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPatternLayover(JourneyPatternLayoverStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
