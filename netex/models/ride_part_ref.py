from __future__ import annotations

from dataclasses import dataclass

from .ride_part_ref_structure import RidePartRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RidePartRef(RidePartRefStructure):
    """
    Reference to a RIDE PART. +V2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
