from __future__ import annotations

from dataclasses import dataclass, field

from .alternative_mode_of_operation_ref_structure import (
    AlternativeModeOfOperationRefStructure,
)
from .name_of_class_alternative_mode_of_operation_ref_structure_type import (
    NameOfClassAlternativeModeOfOperationRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharingModeOfOperationRefStructure(
    AlternativeModeOfOperationRefStructure
):
    """
    Type for a reference to a VEHICLE SHARING MODE OF OPERATION.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: (
        NameOfClassAlternativeModeOfOperationRefStructureType | None
    ) = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
