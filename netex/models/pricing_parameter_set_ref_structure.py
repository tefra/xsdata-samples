from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_pricing_parameter_set_ref_structure_type import (
    NameOfClassPricingParameterSetRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PricingParameterSetRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a PRICING PARAMETERS.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PricingParameterSetRefStructure
    """

    name_of_ref_class: NameOfClassPricingParameterSetRefStructureType = field(
        default=NameOfClassPricingParameterSetRefStructureType.PRICING_PARAMETER_SET,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
