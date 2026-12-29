from __future__ import annotations

from dataclasses import dataclass

from .deck_entrance_version_structure import DeckEntranceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerEntranceVersionStructure(DeckEntranceVersionStructure):
    """
    Type for a PASSENGER ENTRANCE.
    """

    class Meta:
        name = "PassengerEntrance_VersionStructure"
