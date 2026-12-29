from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_suspending_ref_structure_type import (
    NameOfClassSuspendingRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SuspendingRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a SUSPENDING.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SuspendingRefStructure
    """

    name_of_ref_class: NameOfClassSuspendingRefStructureType = field(
        default=NameOfClassSuspendingRefStructureType.SUSPENDING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
