from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_service_feature_ref_structure_type import (
    NameOfClassTypeOfServiceFeatureRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfServiceFeatureRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF SERVICE FEATURE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfServiceFeatureRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfServiceFeatureRefStructureType = field(
        default=NameOfClassTypeOfServiceFeatureRefStructureType.TYPE_OF_SERVICE_FEATURE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
