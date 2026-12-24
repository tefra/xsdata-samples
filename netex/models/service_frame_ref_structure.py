from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_service_frame_ref_structure_type import (
    NameOfClassServiceFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceFrameRefStructure(VersionFrameRefStructure):
    name_of_ref_class: NameOfClassServiceFrameRefStructureType = field(
        default=NameOfClassServiceFrameRefStructureType.SERVICE_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
