from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_pricing_service_ref_structure_type import (
    NameOfClassPricingServiceRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PricingServiceRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassPricingServiceRefStructureType = field(
        default=NameOfClassPricingServiceRefStructureType.PRICING_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
