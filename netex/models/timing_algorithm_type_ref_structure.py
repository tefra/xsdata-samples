from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_timing_algorithm_type_ref_structure_type import (
    NameOfClassTimingAlgorithmTypeRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimingAlgorithmTypeRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TIMING ALGORITHM TYPE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TimingAlgorithmTypeRefStructure
    """

    name_of_ref_class: NameOfClassTimingAlgorithmTypeRefStructureType = field(
        default=NameOfClassTimingAlgorithmTypeRefStructureType.TIMING_ALGORITHM_TYPE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
