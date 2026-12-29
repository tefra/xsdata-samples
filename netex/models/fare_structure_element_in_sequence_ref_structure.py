from __future__ import annotations

from dataclasses import dataclass, field

from .fare_element_in_sequence_ref_structure import (
    FareElementInSequenceRefStructure,
)
from .name_of_class_fare_structure_element_in_sequence_ref_structure_type import (
    NameOfClassFareStructureElementInSequenceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareStructureElementInSequenceRefStructure(
    FareElementInSequenceRefStructure
):
    """
    Type for Reference to a FARE STRUCTURE ELEMENT IN SEQUENCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareStructureElementInSequenceRefStructure
    """

    name_of_ref_class: NameOfClassFareStructureElementInSequenceRefStructureType = field(
        default=NameOfClassFareStructureElementInSequenceRefStructureType.FARE_STRUCTURE_ELEMENT_IN_SEQUENCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
