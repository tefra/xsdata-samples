from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_transferability_ref_structure_type import (
    NameOfClassTransferabilityRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransferabilityRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a TRANSFERABILITY USAGE PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TransferabilityRefStructure
    """

    name_of_ref_class: NameOfClassTransferabilityRefStructureType = field(
        default=NameOfClassTransferabilityRefStructureType.TRANSFERABILITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
