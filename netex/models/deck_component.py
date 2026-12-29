from __future__ import annotations

from dataclasses import dataclass

from .deck_component_version_structure import DeckComponentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckComponent(DeckComponentVersionStructure):
    """
    An abstract element providing common features for spatially located
    elements within the DECK PLAN. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
