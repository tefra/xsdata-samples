from __future__ import annotations

from dataclasses import dataclass, field

from .point_on_section_versioned_child_structure import (
    PointOnSectionVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOnSection(PointOnSectionVersionedChildStructure):
    """
    POINT on a SECTION. +v1.1.

    Attributes:
        id: Identifier of POINT ON SECTION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
