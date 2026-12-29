from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_composite_frame_ref_structure_type import (
    NameOfClassCompositeFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CompositeFrameRefStructure(VersionFrameRefStructure):
    """
    Type for a reference to a COMPOSITE FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CompositeFrameRefStructure
    """

    name_of_ref_class: NameOfClassCompositeFrameRefStructureType = field(
        default=NameOfClassCompositeFrameRefStructureType.COMPOSITE_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
