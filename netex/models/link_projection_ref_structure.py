from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_link_projection_ref_structure_type import (
    NameOfClassLinkProjectionRefStructureType,
)
from .projection_ref_structure import ProjectionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LinkProjectionRefStructure(ProjectionRefStructure):
    name_of_ref_class: NameOfClassLinkProjectionRefStructureType = field(
        default=NameOfClassLinkProjectionRefStructureType.LINK_PROJECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
