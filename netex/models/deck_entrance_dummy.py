from __future__ import annotations

from dataclasses import dataclass

from .deck_component_version_structure import DeckComponentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceDummy(DeckComponentVersionStructure):
    """
    Dummy type to work around SG limitations.
    """

    class Meta:
        name = "DeckEntrance_Dummy"
        namespace = "http://www.netex.org.uk/netex"
