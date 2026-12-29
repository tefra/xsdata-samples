from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_observed_passing_time_ref_structure_type import (
    NameOfClassObservedPassingTimeRefStructureType,
)
from .passing_time_ref_structure import PassingTimeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ObservedPassingTimeRefStructure(PassingTimeRefStructure):
    """
    Type for a reference to an OBSERVED PASSING TIME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ObservedPassingTimeRefStructure
    """

    name_of_ref_class: NameOfClassObservedPassingTimeRefStructureType = field(
        default=NameOfClassObservedPassingTimeRefStructureType.OBSERVED_PASSING_TIME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
