from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_individual_passenger_info_ref_structure_type import (
    NameOfClassIndividualPassengerInfoRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class IndividualPassengerInfoRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a INDIVIDUAL PASSENGER INFO.

    Attributes:
        name_of_ref_class: Automatic reference class for
            IndividualPassengerInfoRefStructure
    """

    name_of_ref_class: NameOfClassIndividualPassengerInfoRefStructureType = field(
        default=NameOfClassIndividualPassengerInfoRefStructureType.INDIVIDUAL_PASSENGER_INFO,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
