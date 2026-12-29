from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_frame_ref_structure_type import (
    NameOfClassFareFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareFrameRefStructure(VersionFrameRefStructure):
    """
    Type for a reference to a FARE FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareFrameRefStructure
    """

    name_of_ref_class: NameOfClassFareFrameRefStructureType = field(
        default=NameOfClassFareFrameRefStructureType.FARE_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
