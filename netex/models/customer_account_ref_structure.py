from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_customer_account_ref_structure_type import (
    NameOfClassCustomerAccountRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerAccountRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a CUSTOMER ACCOUNT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CustomerAccountRefStructure
    """

    name_of_ref_class: NameOfClassCustomerAccountRefStructureType = field(
        default=NameOfClassCustomerAccountRefStructureType.CUSTOMER_ACCOUNT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
