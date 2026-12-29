from __future__ import annotations

from dataclasses import dataclass

from .spot_affinity_ref_structure import SpotAffinityRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotAffinityRef(SpotAffinityRefStructure):
    """
    Reference to a SPOT AFFINITY. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
