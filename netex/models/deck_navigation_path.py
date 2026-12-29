from __future__ import annotations

from dataclasses import dataclass, field

from .deck_navigation_path_version_structure import (
    DeckNavigationPathVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckNavigationPath(DeckNavigationPathVersionStructure):
    """
    A designated path between two places within a DECK PLAN.

    May include an ordered sequence of DECK PATH LINKs. +v2.0.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
