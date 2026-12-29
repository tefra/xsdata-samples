from __future__ import annotations

from dataclasses import dataclass

from .place_ref_structure import PlaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GenericPathJunctionRefStructure(PlaceRefStructure):
    """
    Type for a reference to a PATH JUNCTION.
    """
