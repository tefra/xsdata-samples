from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_rental_option_ref_structure_type import (
    NameOfClassRentalOptionRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RentalOptionRefStructure(UsageParameterRefStructure):
    name_of_ref_class: NameOfClassRentalOptionRefStructureType = field(
        default=NameOfClassRentalOptionRefStructureType.RENTAL_OPTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
