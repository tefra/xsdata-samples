from __future__ import annotations

from dataclasses import dataclass, field

from .customer_eligibility_ref_structure import CustomerEligibilityRefStructure
from .name_of_class_residential_qualification_eligibility_ref_structure_type import (
    NameOfClassResidentialQualificationEligibilityRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResidentialQualificationEligibilityRefStructure(
    CustomerEligibilityRefStructure
):
    """
    Type for Reference to a RESIDENTIAL QUALIFICATION ELIGIBILITY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ResidentialQualificationEligibilityRefStructure
    """

    name_of_ref_class: NameOfClassResidentialQualificationEligibilityRefStructureType = field(
        default=NameOfClassResidentialQualificationEligibilityRefStructureType.RESIDENTIAL_QUALIFICATION_ELIGIBILITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
