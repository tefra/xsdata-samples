from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_mobility_service_frame_ref_structure_type import (
    NameOfClassMobilityServiceFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityServiceFrameRefStructure(VersionFrameRefStructure):
    """
    Type for a reference to a MOBILITY SERVICE FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            MobilityServiceFrameRefStructure
    """

    name_of_ref_class: NameOfClassMobilityServiceFrameRefStructureType = field(
        default=NameOfClassMobilityServiceFrameRefStructureType.MOBILITY_SERVICE_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
