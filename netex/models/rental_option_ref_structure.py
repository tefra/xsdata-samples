from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_rental_option_ref_structure_type import (
    NameOfClassRentalOptionRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RentalOptionRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a RENTAL OPTION usage parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RentalOptionRefStructure
    """

    name_of_ref_class: NameOfClassRentalOptionRefStructureType = field(
        default=NameOfClassRentalOptionRefStructureType.RENTAL_OPTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
