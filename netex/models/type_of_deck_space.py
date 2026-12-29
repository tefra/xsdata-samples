from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_deck_space_value_structure import TypeOfDeckSpaceValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfDeckSpace(TypeOfDeckSpaceValueStructure):
    """
    Classification for DECK SPACE, e.g. as WC, Restaurant, luggage area,
    etc. +v2.0.

    Attributes:
        id: Identifier of TYPE OF DECK SPACE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
