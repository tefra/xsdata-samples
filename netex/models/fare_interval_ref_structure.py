from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_interval_ref_structure_type import (
    NameOfClassFareIntervalRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareIntervalRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a FARE INTERVAL.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareIntervalRefStructure
    """

    name_of_ref_class: NameOfClassFareIntervalRefStructureType = field(
        default=NameOfClassFareIntervalRefStructureType.FARE_INTERVAL,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
