from __future__ import annotations

from dataclasses import dataclass, field

from .link_on_section_versioned_child_structure import (
    LinkOnSectionVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LinkOnSection(LinkOnSectionVersionedChildStructure):
    """
    LINK on a SECTION. +v1.1.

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
