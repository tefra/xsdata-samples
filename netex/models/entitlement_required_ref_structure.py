from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_entitlement_required_ref_structure_type import (
    NameOfClassEntitlementRequiredRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntitlementRequiredRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a ENTITLEMENT REQUIRED PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            EntitlementRequiredRefStructure
    """

    name_of_ref_class: NameOfClassEntitlementRequiredRefStructureType = field(
        default=NameOfClassEntitlementRequiredRefStructureType.ENTITLEMENT_REQUIRED,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
