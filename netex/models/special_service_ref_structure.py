from __future__ import annotations

from dataclasses import dataclass, field

from .journey_ref_structure import JourneyRefStructure
from .name_of_class_special_service_ref_structure_type import (
    NameOfClassSpecialServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpecialServiceRefStructure(JourneyRefStructure):
    """
    Type for a reference to a SPECIAL SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SpecialServiceRefStructure
    """

    name_of_ref_class: NameOfClassSpecialServiceRefStructureType = field(
        default=NameOfClassSpecialServiceRefStructureType.SPECIAL_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
