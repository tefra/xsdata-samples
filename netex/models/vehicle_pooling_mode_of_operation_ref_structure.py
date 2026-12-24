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
class VehiclePoolingModeOfOperationRefStructure(
    AlternativeModeOfOperationRefStructure
):
    name_of_ref_class: (
        NameOfClassAlternativeModeOfOperationRefStructureType | None
    ) = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
