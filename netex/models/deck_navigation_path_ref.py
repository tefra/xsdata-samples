from __future__ import annotations

from dataclasses import dataclass

from .deck_navigation_path_ref_structure import DeckNavigationPathRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckNavigationPathRef(DeckNavigationPathRefStructure):
    """
    Reference to a DECK NAVIGATION PATH.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
