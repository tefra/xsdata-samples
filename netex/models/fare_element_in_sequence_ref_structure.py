from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_element_in_sequence_ref_structure_type import (
    NameOfClassFareElementInSequenceRefStructureType,
)
from .ordered_version_of_object_ref_structure import (
    OrderedVersionOfObjectRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareElementInSequenceRefStructure(OrderedVersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassFareElementInSequenceRefStructureType = field(
        default=NameOfClassFareElementInSequenceRefStructureType.FARE_ELEMENT_IN_SEQUENCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
