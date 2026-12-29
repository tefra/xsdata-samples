from __future__ import annotations

from dataclasses import dataclass, field

from .deck_level_ref import DeckLevelRef
from .deck_navigation_paths_rel_structure import (
    DeckNavigationPathsRelStructure,
)
from .deck_path_junction_refs_rel_structure import (
    DeckPathJunctionRefsRelStructure,
)
from .deck_path_link_refs_rel_structure import DeckPathLinkRefsRelStructure
from .deck_spaces_rel_structure import DeckSpacesRelStructure
from .multilingual_string import MultilingualString
from .spot_columns_rel_structure import SpotColumnsRelStructure
from .spot_rows_rel_structure import SpotRowsRelStructure
from .zone_version_structure import ZoneVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckVersionStructure(ZoneVersionStructure):
    """
    Type for a DECK.

    Attributes:
        label: Name of DECK.
        deck_level_ref:
        deck_spaces: DECK SPACEs in DECK PLAN.
        spot_rows: Rows on DECK.
        spot_columns: COLUMNs on DECK.
        deck_path_junctions: PATH JUNCTIONs for DECK
        deck_path_links: PATH LINKs for DECK
        deck_navigation_paths: NAVIGATION PATHs for DECK
    """

    class Meta:
        name = "Deck_VersionStructure"

    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_level_ref: DeckLevelRef | None = field(
        default=None,
        metadata={
            "name": "DeckLevelRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_spaces: DeckSpacesRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckSpaces",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    spot_rows: SpotRowsRelStructure | None = field(
        default=None,
        metadata={
            "name": "spotRows",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    spot_columns: SpotColumnsRelStructure | None = field(
        default=None,
        metadata={
            "name": "spotColumns",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_path_junctions: DeckPathJunctionRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckPathJunctions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_path_links: DeckPathLinkRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckPathLinks",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_navigation_paths: DeckNavigationPathsRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckNavigationPaths",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
