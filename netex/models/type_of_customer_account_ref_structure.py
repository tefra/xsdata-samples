from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_customer_account_ref_structure_type import (
    NameOfClassTypeOfCustomerAccountRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfCustomerAccountRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF CUSTOMER ACCOUNT .

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfCustomerAccountRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfCustomerAccountRefStructureType = field(
        default=NameOfClassTypeOfCustomerAccountRefStructureType.TYPE_OF_CUSTOMER_ACCOUNT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
