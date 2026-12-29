from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_series_constraint_ref_structure_type import (
    NameOfClassSeriesConstraintRefStructureType,
)
from .series_constraint_ref_structure_dummy import (
    SeriesConstraintRefStructureDummy,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SeriesConstraintRefStructure(SeriesConstraintRefStructureDummy):
    """
    Type for Reference to a SERIES CONSTRAINT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SeriesConstraintRefStructure
    """

    name_of_ref_class: NameOfClassSeriesConstraintRefStructureType = field(
        default=NameOfClassSeriesConstraintRefStructureType.SERIES_CONSTRAINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
