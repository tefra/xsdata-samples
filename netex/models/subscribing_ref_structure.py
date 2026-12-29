from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_subscribing_ref_structure_type import (
    NameOfClassSubscribingRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SubscribingRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a SUBSCRIBING usage parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SubscribingRefStructure
    """

    name_of_ref_class: NameOfClassSubscribingRefStructureType = field(
        default=NameOfClassSubscribingRefStructureType.SUBSCRIBING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
