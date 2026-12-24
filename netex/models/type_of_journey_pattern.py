from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_journey_pattern_value_structure import (
    TypeOfJourneyPatternValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfJourneyPattern(TypeOfJourneyPatternValueStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
