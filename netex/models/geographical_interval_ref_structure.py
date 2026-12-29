from __future__ import annotations

from dataclasses import dataclass, field

from .fare_interval_ref_structure import FareIntervalRefStructure
from .name_of_class_geographical_interval_ref_structure_type import (
    NameOfClassGeographicalIntervalRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeographicalIntervalRefStructure(FareIntervalRefStructure):
    """
    Type for Reference to a GEOGRAPHICAL INTERVAL.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GeographicalIntervalRefStructure
    """

    name_of_ref_class: NameOfClassGeographicalIntervalRefStructureType = field(
        default=NameOfClassGeographicalIntervalRefStructureType.GEOGRAPHICAL_INTERVAL,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
