from __future__ import annotations

from dataclasses import dataclass, field

from .point_on_line_section_versioned_child_structure import (
    PointOnLineSectionVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOnLineSection(PointOnLineSectionVersionedChildStructure):
    """
    Inclusion of a POINT on a LINE SECTION. +v1.1.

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
