from __future__ import annotations

from dataclasses import dataclass

from .generic_path_junction_ref_structure import (
    GenericPathJunctionRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPathJunctionRefStructure(GenericPathJunctionRefStructure):
    """
    Type for a reference to a DECK PATH JUNCTION.
    """
