from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_customer_payment_means_ref_structure_type import (
    NameOfClassCustomerPaymentMeansRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerPaymentMeansRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a CUSTOMER PAYMENT MEANS .

    Attributes:
        name_of_ref_class: Automatic reference class for
            CustomerPaymentMeansRefStructure
    """

    name_of_ref_class: NameOfClassCustomerPaymentMeansRefStructureType = field(
        default=NameOfClassCustomerPaymentMeansRefStructureType.CUSTOMER_PAYMENT_MEANS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
