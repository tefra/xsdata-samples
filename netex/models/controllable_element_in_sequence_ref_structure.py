from __future__ import annotations

from dataclasses import dataclass, field

from .fare_element_in_sequence_ref_structure import (
    FareElementInSequenceRefStructure,
)
from .name_of_class_controllable_element_in_sequence_ref_structure_type import (
    NameOfClassControllableElementInSequenceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ControllableElementInSequenceRefStructure(
    FareElementInSequenceRefStructure
):
    """
    Type for Reference to an CONTROLLABLE ELEMENT IN SEQUENCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ControllableElementInSequenceRefStructure
    """

    name_of_ref_class: NameOfClassControllableElementInSequenceRefStructureType = field(
        default=NameOfClassControllableElementInSequenceRefStructureType.CONTROLLABLE_ELEMENT_IN_SEQUENCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
