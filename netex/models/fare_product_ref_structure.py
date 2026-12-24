from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_product_ref_structure_type import (
    NameOfClassFareProductRefStructureType,
)
from .service_access_right_ref_structure import ServiceAccessRightRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareProductRefStructure(ServiceAccessRightRefStructure):
    name_of_ref_class: NameOfClassFareProductRefStructureType | None = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
