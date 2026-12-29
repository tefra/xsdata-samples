from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_resource_frame_ref_structure_type import (
    NameOfClassResourceFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResourceFrameRefStructure(VersionFrameRefStructure):
    """
    Type for a reference to a RESOURCE FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ResourceFrameRefStructure
    """

    name_of_ref_class: NameOfClassResourceFrameRefStructureType = field(
        default=NameOfClassResourceFrameRefStructureType.RESOURCE_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
