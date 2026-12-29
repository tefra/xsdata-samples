from __future__ import annotations

from dataclasses import dataclass, field

from .management_agent_version_structure import ManagementAgentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ManagementAgent(ManagementAgentVersionStructure):
    """
    ORGANISATION that manages data or a SITE or FACILITY.

    Attributes:
        id: Identifier of MANAGEMENT AGENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
