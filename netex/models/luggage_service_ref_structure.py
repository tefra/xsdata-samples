from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_luggage_service_ref_structure_type import (
    NameOfClassLuggageServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageServiceRefStructure(LocalServiceRefStructure):
    """
    Type for a reference to an LUGGAGE SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            LuggageServiceRefStructure
    """

    name_of_ref_class: NameOfClassLuggageServiceRefStructureType = field(
        default=NameOfClassLuggageServiceRefStructureType.LUGGAGE_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
