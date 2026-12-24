from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_delivery_variant_ref_structure_type import (
    NameOfClassTypeOfDeliveryVariantRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfDeliveryVariantRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfDeliveryVariantRefStructureType = field(
        default=NameOfClassTypeOfDeliveryVariantRefStructureType.TYPE_OF_DELIVERY_VARIANT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
