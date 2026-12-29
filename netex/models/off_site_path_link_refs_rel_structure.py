from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .deck_path_link_ref import DeckPathLinkRef
from .off_site_path_link_ref import OffSitePathLinkRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .path_link_ref import PathLinkRef
from .path_link_ref_by_value import PathLinkRefByValue
from .site_path_link_ref import SitePathLinkRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OffSitePathLinkRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of references to a OFF SITE PATH LINK.
    """

    class Meta:
        name = "offSitePathLinkRefs_RelStructure"

    choice: Sequence[
        DeckPathLinkRef
        | OffSitePathLinkRef
        | PathLinkRef
        | SitePathLinkRef
        | PathLinkRefByValue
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
                    "name": "PathLinkRefByValue",
                    "type": PathLinkRefByValue,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
