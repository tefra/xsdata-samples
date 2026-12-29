from __future__ import annotations

from dataclasses import dataclass

from .trip_pattern_ref_structure import TripPatternRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TripPatternRef(TripPatternRefStructure):
    """
    Reference to a TRIP PATTERN.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
