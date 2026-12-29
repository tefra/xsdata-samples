from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_general_frame_ref_structure_type import (
    NameOfClassGeneralFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeneralFrameRefStructure(VersionFrameRefStructure):
    """
    Type for a reference to a GENERAL FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GeneralFrameRefStructure
    """

    name_of_ref_class: NameOfClassGeneralFrameRefStructureType = field(
        default=NameOfClassGeneralFrameRefStructureType.GENERAL_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
