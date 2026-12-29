from __future__ import annotations

from dataclasses import dataclass

from .private_leg_ref_structure import PrivateLegRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PrivateLegRef(PrivateLegRefStructure):
    """
    Reference to a PRIVATE LEG. +V2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
