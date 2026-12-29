from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_journey_part_couple_ref_structure_type import (
    NameOfClassJourneyPartCoupleRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPartCoupleRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a JOURNEY PART COUPLE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            JourneyPartCoupleRefStructure
    """

    name_of_ref_class: NameOfClassJourneyPartCoupleRefStructureType = field(
        default=NameOfClassJourneyPartCoupleRefStructureType.JOURNEY_PART_COUPLE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
