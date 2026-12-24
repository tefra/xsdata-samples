from __future__ import annotations

from dataclasses import dataclass, field

from .address_ref_structure import AddressRefStructure
from .name_of_class_postal_address_ref_structure_type import (
    NameOfClassPostalAddressRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PostalAddressRefStructure(AddressRefStructure):
    name_of_ref_class: NameOfClassPostalAddressRefStructureType = field(
        default=NameOfClassPostalAddressRefStructureType.POSTAL_ADDRESS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
