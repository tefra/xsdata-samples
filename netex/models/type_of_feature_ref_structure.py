from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_feature_ref_structure_type import (
    NameOfClassTypeOfFeatureRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFeatureRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF FEATURE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfFeatureRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfFeatureRefStructureType = field(
        default=NameOfClassTypeOfFeatureRefStructureType.TYPE_OF_FEATURE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
