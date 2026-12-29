from __future__ import annotations

from dataclasses import dataclass

from .link_version_structure import LinkVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class InfrastructureLinkDummy(LinkVersionStructure):
    """
    A Dummy Supertype for Infrastructure Link Types.
    """

    class Meta:
        name = "InfrastructureLink_Dummy"
        namespace = "http://www.netex.org.uk/netex"
