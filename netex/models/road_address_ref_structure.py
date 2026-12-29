from __future__ import annotations

from dataclasses import dataclass, field

from .address_ref_structure import AddressRefStructure
from .name_of_class_address_ref_structure_type import (
    NameOfClassAddressRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoadAddressRefStructure(AddressRefStructure):
    """
    Type for a reference to a TYPE OF ACTIVATION.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassAddressRefStructureType = field(
        default=NameOfClassAddressRefStructureType.ROAD_ADDRESS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
