from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_left_luggage_service_ref_structure_type import (
    NameOfClassLeftLuggageServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LeftLuggageServiceRefStructure(LocalServiceRefStructure):
    """
    Type for a reference to an LEFT LUGGAGE SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            LeftLuggageServiceRefStructure
    """

    name_of_ref_class: NameOfClassLeftLuggageServiceRefStructureType = field(
        default=NameOfClassLeftLuggageServiceRefStructureType.LEFT_LUGGAGE_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
