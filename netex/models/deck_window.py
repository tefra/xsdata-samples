from __future__ import annotations

from dataclasses import dataclass, field

from .deck_window_version_structure import DeckWindowVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckWindow(DeckWindowVersionStructure):
    """
    A window onto a DECK SPACE. +v2.0.

    Attributes:
        id: Identifier of DECK WINDOW.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
