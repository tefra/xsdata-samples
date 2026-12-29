from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_estimated_passing_time_ref_structure_type import (
    NameOfClassEstimatedPassingTimeRefStructureType,
)
from .passing_time_ref_structure import PassingTimeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EstimatedPassingTimeRefStructure(PassingTimeRefStructure):
    """
    Type for a reference to an ESTIMATED PASSING TIME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            EstimatedPassingTimeRefStructure
    """

    name_of_ref_class: NameOfClassEstimatedPassingTimeRefStructureType = field(
        default=NameOfClassEstimatedPassingTimeRefStructureType.ESTIMATED_PASSING_TIME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
