from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_infrastructure_frame_ref_structure_type import (
    NameOfClassInfrastructureFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class InfrastructureFrameRefStructure(VersionFrameRefStructure):
    """
    Type for a reference to an INFRASTRUCTURE FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            InfrastructureFrameRefStructure
    """

    name_of_ref_class: NameOfClassInfrastructureFrameRefStructureType = field(
        default=NameOfClassInfrastructureFrameRefStructureType.INFRASTRUCTURE_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
