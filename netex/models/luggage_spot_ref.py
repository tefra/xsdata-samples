from __future__ import annotations

from dataclasses import dataclass

from .luggage_spot_ref_structure import LuggageSpotRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageSpotRef(LuggageSpotRefStructure):
    """
    Reference to a LUGGAGE SPOT. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
