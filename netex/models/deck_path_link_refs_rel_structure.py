from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .deck_path_link import DeckPathLink
from .deck_path_link_ref import DeckPathLinkRef
from .off_site_path_link_ref import OffSitePathLinkRef
from .path_link_ref import PathLinkRef
from .site_path_link_ref import SitePathLinkRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPathLinkRefsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of DECK PATH LINKs.
    """

    class Meta:
        name = "deckPathLinkRefs_RelStructure"

    choice: Sequence[
        DeckPathLinkRef
        | OffSitePathLinkRef
        | PathLinkRef
        | SitePathLinkRef
        | DeckPathLink
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DeckPathLinkRef",
                    "type": DeckPathLinkRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OffSitePathLinkRef",
                    "type": OffSitePathLinkRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PathLinkRef",
                    "type": PathLinkRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SitePathLinkRef",
                    "type": SitePathLinkRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DeckPathLink",
                    "type": DeckPathLink,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
