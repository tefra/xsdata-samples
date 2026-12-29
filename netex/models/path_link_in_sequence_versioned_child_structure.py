from __future__ import annotations

from dataclasses import dataclass, field

from .deck_path_link_ref import DeckPathLinkRef
from .link_in_link_sequence_versioned_child_structure import (
    LinkInLinkSequenceVersionedChildStructure,
)
from .multilingual_string import MultilingualString
from .off_site_path_link_ref import OffSitePathLinkRef
from .path_heading_enumeration import PathHeadingEnumeration
from .path_link_ref import PathLinkRef
from .path_link_view import PathLinkView
from .site_path_link_ref import SitePathLinkRef
from .transition_enumeration import TransitionEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathLinkInSequenceVersionedChildStructure(
    LinkInLinkSequenceVersionedChildStructure
):
    """
    Type for a PATH LINK IN SEQUENCE.

    Attributes:
        generic_path_link_ref:
        reverse: Whether link is navigated in to / from, i.e. reverse
            direction . Default is false, i.e. from to.
        heading: Whether step is left right or forward.
        transition: Whether step is up down or level in direction of
            use.
        instruction: Instruction for following path
        label: Label on step.
        views: Instructions on how step view should be presented.
    """

    class Meta:
        name = "PathLinkInSequence_VersionedChildStructure"

    generic_path_link_ref: (
        DeckPathLinkRef | OffSitePathLinkRef | PathLinkRef | SitePathLinkRef
    ) = field(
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
            ),
        }
    )
    reverse: bool | None = field(
        default=None,
        metadata={
            "name": "Reverse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    heading: PathHeadingEnumeration | None = field(
        default=None,
        metadata={
            "name": "Heading",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transition: TransitionEnumeration | None = field(
        default=None,
        metadata={
            "name": "Transition",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    instruction: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Instruction",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    views: PathLinkInSequenceVersionedChildStructure.Views | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

    @dataclass(kw_only=True)
    class Views:
        path_link_view: PathLinkView = field(
            metadata={
                "name": "PathLinkView",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            }
        )
