from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_mobility_journey_frame_ref_structure_type import (
    NameOfClassMobilityJourneyFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityJourneyFrameRefStructure(VersionFrameRefStructure):
    """
    Type for a reference to a MOBILITY JOURNEY FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            MobilityJourneyFrameRefStructure
    """

    name_of_ref_class: NameOfClassMobilityJourneyFrameRefStructureType = field(
        default=NameOfClassMobilityJourneyFrameRefStructureType.MOBILITY_JOURNEY_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
