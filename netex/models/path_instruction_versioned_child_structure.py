from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .deck_path_link_ref import DeckPathLinkRef
from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString
from .off_site_path_link_ref import OffSitePathLinkRef
from .path_heading_enumeration import PathHeadingEnumeration
from .path_link_ref import PathLinkRef
from .site_path_link_ref import SitePathLinkRef
from .transition_enumeration import TransitionEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathInstructionVersionedChildStructure(VersionedChildStructure):
    """
    Type for a PATH INSTRUCTION.

    Attributes:
        generic_path_link_ref:
        path_heading: Heading used in Instruction.
        distance: Distance to use in instruction
        transition: Transition used in instruction.
        instruction: Instruction for using path as text.
        order: order of instructions -v2.0
    """

    class Meta:
        name = "PathInstruction_VersionedChildStructure"

    generic_path_link_ref: (
        DeckPathLinkRef
        | OffSitePathLinkRef
        | PathLinkRef
        | SitePathLinkRef
        | None
    ) = field(
        default=None,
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
        },
    )
    path_heading: PathHeadingEnumeration | None = field(
        default=None,
        metadata={
            "name": "PathHeading",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    distance: Decimal | None = field(
        default=None,
        metadata={
            "name": "Distance",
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
    instruction: MultilingualString = field(
        metadata={
            "name": "Instruction",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    order: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
