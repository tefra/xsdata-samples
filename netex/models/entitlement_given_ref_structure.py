from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_entitlement_given_ref_structure_type import (
    NameOfClassEntitlementGivenRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntitlementGivenRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a ENTITLEMENT GIVEN PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            EntitlementGivenRefStructure
    """

    name_of_ref_class: NameOfClassEntitlementGivenRefStructureType = field(
        default=NameOfClassEntitlementGivenRefStructureType.ENTITLEMENT_GIVEN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
