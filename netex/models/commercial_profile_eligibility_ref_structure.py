from __future__ import annotations

from dataclasses import dataclass, field

from .customer_eligibility_ref_structure import CustomerEligibilityRefStructure
from .name_of_class_commercial_profile_eligibility_ref_structure_type import (
    NameOfClassCommercialProfileEligibilityRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CommercialProfileEligibilityRefStructure(
    CustomerEligibilityRefStructure
):
    """
    Type for Reference to a COMMERCIAL PROFILE ELIGIBILITY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CommercialProfileEligibilityRefStructure
    """

    name_of_ref_class: NameOfClassCommercialProfileEligibilityRefStructureType = field(
        default=NameOfClassCommercialProfileEligibilityRefStructureType.COMMERCIAL_PROFILE_ELIGIBILITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
