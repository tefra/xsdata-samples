from __future__ import annotations

from dataclasses import dataclass

from .ride_leg_ref_structure import RideLegRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RideLegRef(RideLegRefStructure):
    """
    Reference to a RIDE LEG. +V2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
