from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_point_of_interest_classification_ref_structure_type import (
    NameOfClassPointOfInterestClassificationRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestClassificationRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a POINT OF INTEREST CLASSIFICATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PointOfInterestClassificationRefStructure
    """

    name_of_ref_class: NameOfClassPointOfInterestClassificationRefStructureType = field(
        default=NameOfClassPointOfInterestClassificationRefStructureType.POINT_OF_INTEREST_CLASSIFICATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
