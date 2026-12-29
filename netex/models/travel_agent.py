from __future__ import annotations

from dataclasses import dataclass, field

from .travel_agent_version_structure import TravelAgentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TravelAgent(TravelAgentVersionStructure):
    """
    A travel agent who can retail travel products.

    Attributes:
        id: Identifier of TRAVEL AGENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
