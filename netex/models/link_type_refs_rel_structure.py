from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .type_of_link_ref import TypeOfLinkRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LinkTypeRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of TYPEs OF LINK.

    Attributes:
        type_of_link_ref: Reference to a TYPE OF LINK.
    """

    class Meta:
        name = "linkTypeRefs_RelStructure"

    type_of_link_ref: Sequence[TypeOfLinkRef] = field(
        default_factory=list,
        metadata={
            "name": "TypeOfLinkRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
