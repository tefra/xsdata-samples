from __future__ import annotations

from dataclasses import dataclass

from .leg_ref_structure import LegRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LegRef(LegRefStructure):
    """
    Reference to a LEG. +V2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
