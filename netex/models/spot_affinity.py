from __future__ import annotations

from dataclasses import dataclass, field

from .spot_affinity_version_structure import SpotAffinityVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotAffinity(SpotAffinityVersionStructure):
    """
    A group of proximate seats suitable for selection for use by a group of
    travellers, for example, as being side by side, face to face, around a
    table, near a wheelchair spot, etc. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
