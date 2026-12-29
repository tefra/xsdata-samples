from __future__ import annotations

from dataclasses import dataclass

from .type_of_deck_space_profile_ref_structure import (
    TypeOfDeckSpaceProfileRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfDeckSpaceRef(TypeOfDeckSpaceProfileRefStructure):
    """
    Reference to a TYPE OF DECK SPACE PROFILE. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
