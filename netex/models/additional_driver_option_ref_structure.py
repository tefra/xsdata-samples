from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_additional_driver_option_ref_structure_type import (
    NameOfClassAdditionalDriverOptionRefStructureType,
)
from .rental_option_ref_structure import RentalOptionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AdditionalDriverOptionRefStructure(RentalOptionRefStructure):
    """
    Type for Reference to a ADDITIONAL DRIVER OPTION usage parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AdditionalDriverOptionRefStructure
    """

    name_of_ref_class: NameOfClassAdditionalDriverOptionRefStructureType = field(
        default=NameOfClassAdditionalDriverOptionRefStructureType.ADDITIONAL_DRIVER_OPTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
