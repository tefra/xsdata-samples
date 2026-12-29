from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_taxi_rank_ref_structure_type import (
    NameOfClassTaxiRankRefStructureType,
)
from .stop_place_ref_structure import StopPlaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiRankRefStructure(StopPlaceRefStructure):
    """
    Type for a reference to a TAXI RANK.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TaxiRankRefStructure
    """

    name_of_ref_class: NameOfClassTaxiRankRefStructureType = field(
        default=NameOfClassTaxiRankRefStructureType.TAXI_RANK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
