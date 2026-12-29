from __future__ import annotations

from dataclasses import dataclass, field

from .link_in_journey_pattern_versioned_child_structure import (
    LinkInJourneyPatternVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LinkInJourneyPattern(LinkInJourneyPatternVersionedChildStructure):
    """
    A SERVICE LINK or TIMING LINK in a JOURNEY PATTERN with its order in
    that JOURNEY PATTERN.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
