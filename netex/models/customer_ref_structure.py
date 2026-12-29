from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_customer_ref_structure_type import (
    NameOfClassCustomerRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a CUSTOMER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CustomerRefStructure
    """

    name_of_ref_class: NameOfClassCustomerRefStructureType = field(
        default=NameOfClassCustomerRefStructureType.CUSTOMER,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
