from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_individual_traveller_ref_structure_type import (
    NameOfClassIndividualTravellerRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class IndividualTravellerRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a INDIVIDUAL TRAVELLER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            IndividualTravellerRefStructure
    """

    name_of_ref_class: NameOfClassIndividualTravellerRefStructureType = field(
        default=NameOfClassIndividualTravellerRefStructureType.INDIVIDUAL_TRAVELLER,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
