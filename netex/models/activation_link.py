from __future__ import annotations

from dataclasses import dataclass, field

from .activation_link_version_structure import ActivationLinkVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ActivationLink(ActivationLinkVersionStructure):
    """
    A LINK where a control process is activated when a vehicle passes it.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
