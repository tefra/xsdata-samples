from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_accommodation_ref_structure_type import (
    NameOfClassAccommodationRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccommodationRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a ACCOMMODATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AccommodationRefStructure
    """

    name_of_ref_class: NameOfClassAccommodationRefStructureType = field(
        default=NameOfClassAccommodationRefStructureType.ACCOMMODATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
