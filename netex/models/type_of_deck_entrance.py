from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_deck_entrance_value_structure import (
    TypeOfDeckEntranceValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfDeckEntrance(TypeOfDeckEntranceValueStructure):
    """
    Classification for TYPE OF DECK ENTRANCE . +v2.0.

    Attributes:
        id: Identifier of TYPE OF DECK ENTRANCE,
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
