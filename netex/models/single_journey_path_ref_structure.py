from __future__ import annotations

from dataclasses import dataclass, field

from .link_sequence_ref_structure import LinkSequenceRefStructure
from .name_of_class_single_journey_path_ref_structure_type import (
    NameOfClassSingleJourneyPathRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SingleJourneyPathRefStructure(LinkSequenceRefStructure):
    """
    Type for a reference to a SINGLE JOURNEY PATH.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SingleJourneyPathRefStructure
    """

    name_of_ref_class: NameOfClassSingleJourneyPathRefStructureType = field(
        default=NameOfClassSingleJourneyPathRefStructureType.SINGLE_JOURNEY_PATH,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
