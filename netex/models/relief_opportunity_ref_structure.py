from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_relief_opportunity_ref_structure_type import (
    NameOfClassReliefOpportunityRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReliefOpportunityRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a RELIEF OPPORTUNITY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ReliefOpportunityRefStructure
    """

    name_of_ref_class: NameOfClassReliefOpportunityRefStructureType = field(
        default=NameOfClassReliefOpportunityRefStructureType.RELIEF_OPPORTUNITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
