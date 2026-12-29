from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_payment_method_ref_structure_type import (
    NameOfClassTypeOfPaymentMethodRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfPaymentMethodRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF PAYMENT METHOD. +v1.2.2.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfPaymentMethodRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfPaymentMethodRefStructureType = field(
        default=NameOfClassTypeOfPaymentMethodRefStructureType.TYPE_OF_PAYMENT_METHOD,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
