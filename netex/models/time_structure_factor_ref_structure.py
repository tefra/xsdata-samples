from __future__ import annotations

from dataclasses import dataclass, field

from .fare_structure_factor_ref_structure import (
    FareStructureFactorRefStructure,
)
from .name_of_class_time_structure_factor_ref_structure_type import (
    NameOfClassTimeStructureFactorRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeStructureFactorRefStructure(FareStructureFactorRefStructure):
    """
    Type for Reference to a TIME STRUCTURE FACTOR.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TimeStructureFactorRefStructure
    """

    name_of_ref_class: NameOfClassTimeStructureFactorRefStructureType = field(
        default=NameOfClassTimeStructureFactorRefStructureType.TIME_STRUCTURE_FACTOR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
