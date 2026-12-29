from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_round_trip_ref_structure_type import (
    NameOfClassRoundTripRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoundTripRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a ROUND TRIP PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RoundTripRefStructure
    """

    name_of_ref_class: NameOfClassRoundTripRefStructureType = field(
        default=NameOfClassRoundTripRefStructureType.ROUND_TRIP,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
