from __future__ import annotations

from dataclasses import dataclass, field

from .point_on_line_section_versioned_child_structure import (
    PointOnLineSectionVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOnLineSection(PointOnLineSectionVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
