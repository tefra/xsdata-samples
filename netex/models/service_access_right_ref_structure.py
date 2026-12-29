from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_service_access_right_ref_structure_type import (
    NameOfClassServiceAccessRightRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceAccessRightRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a SERVICE ACCESS RIGHT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServiceAccessRightRefStructure
    """

    name_of_ref_class: NameOfClassServiceAccessRightRefStructureType = field(
        default=NameOfClassServiceAccessRightRefStructureType.SERVICE_ACCESS_RIGHT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
