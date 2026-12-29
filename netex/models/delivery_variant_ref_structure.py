from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_delivery_variant_ref_structure_type import (
    NameOfClassDeliveryVariantRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeliveryVariantRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a DELIVERY VARIANT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DeliveryVariantRefStructure
    """

    name_of_ref_class: NameOfClassDeliveryVariantRefStructureType = field(
        default=NameOfClassDeliveryVariantRefStructureType.DELIVERY_VARIANT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
