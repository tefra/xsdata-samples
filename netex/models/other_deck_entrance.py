from __future__ import annotations

from dataclasses import dataclass, field

from .other_deck_entrance_version_structure import (
    OtherDeckEntranceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OtherDeckEntrance(OtherDeckEntranceVersionStructure):
    """
    An entrance to or within a DECK for use for other purposes than normal
    passenger access.

    E.g. crew, emergency exit, etc. +v2.0.

    Attributes:
        id: Identifier of OTHER DECK ENTRANCE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
