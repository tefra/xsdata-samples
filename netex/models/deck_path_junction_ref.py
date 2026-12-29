from __future__ import annotations

from dataclasses import dataclass

from .generic_path_junction_ref_structure import (
    GenericPathJunctionRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPathJunctionRef(GenericPathJunctionRefStructure):
    """
    Reference to a DECK PATH JUNCTION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
