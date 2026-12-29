from __future__ import annotations

from dataclasses import dataclass, field

from .mode_of_operation_ref_structure import ModeOfOperationRefStructure
from .name_of_class_alternative_mode_of_operation_ref_structure_type import (
    NameOfClassAlternativeModeOfOperationRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AlternativeModeOfOperationRefStructure(ModeOfOperationRefStructure):
    """
    Type for a reference to a ALTERNATIVE MODE OF OPERATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AlternativeModeOfOperationRefStructure
    """

    name_of_ref_class: NameOfClassAlternativeModeOfOperationRefStructureType = field(
        default=NameOfClassAlternativeModeOfOperationRefStructureType.ALTERNATIVE_MODE_OF_OPERATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
