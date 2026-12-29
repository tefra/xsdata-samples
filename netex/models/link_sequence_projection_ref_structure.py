from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_link_sequence_projection_ref_structure_type import (
    NameOfClassLinkSequenceProjectionRefStructureType,
)
from .projection_ref_structure import ProjectionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LinkSequenceProjectionRefStructure(ProjectionRefStructure):
    """
    Type for a reference to a LINK SEQUENCE PROJECTION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            LinkSequenceProjectionRefStructure
    """

    name_of_ref_class: NameOfClassLinkSequenceProjectionRefStructureType = field(
        default=NameOfClassLinkSequenceProjectionRefStructureType.LINK_SEQUENCE_PROJECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
