from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_point_of_interest_ref_structure_type import (
    NameOfClassPointOfInterestRefStructureType,
)
from .site_ref_structure import SiteRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestRefStructure(SiteRefStructure):
    """
    Type for a reference to a POINT OF INTEREST.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PointOfInterestRefStructure
    """

    name_of_ref_class: NameOfClassPointOfInterestRefStructureType = field(
        default=NameOfClassPointOfInterestRefStructureType.POINT_OF_INTEREST,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
