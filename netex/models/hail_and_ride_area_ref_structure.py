from __future__ import annotations

from dataclasses import dataclass, field

from .flexible_quay_ref_structure import FlexibleQuayRefStructure
from .name_of_class_hail_and_ride_area_ref_structure_type import (
    NameOfClassHailAndRideAreaRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class HailAndRideAreaRefStructure(FlexibleQuayRefStructure):
    """
    Type for Unique Reference to a HAIL AND RIDE AREA.

    Attributes:
        name_of_ref_class: Automatic reference class for
            HailAndRideAreaRefStructure
    """

    name_of_ref_class: NameOfClassHailAndRideAreaRefStructureType = field(
        default=NameOfClassHailAndRideAreaRefStructureType.HAIL_AND_RIDE_AREA,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
