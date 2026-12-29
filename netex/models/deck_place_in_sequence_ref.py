from __future__ import annotations

from dataclasses import dataclass

from .deck_place_in_sequence_ref_structure import (
    DeckPlaceInSequenceRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPlaceInSequenceRef(DeckPlaceInSequenceRefStructure):
    """
    Reference to a DECK PLACE IN SEQUENCE.

    If given by context does not need to be stated.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
