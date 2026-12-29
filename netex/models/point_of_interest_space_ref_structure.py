from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_site_component_ref_structure_type import (
    NameOfClassSiteComponentRefStructureType,
)
from .site_component_ref_structure import SiteComponentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestSpaceRefStructure(SiteComponentRefStructure):
    """
    Type for reference to a POINT OF INTEREST SPACE.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassSiteComponentRefStructureType = field(
        default=NameOfClassSiteComponentRefStructureType.POINT_OF_INTEREST_SPACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
