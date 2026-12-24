from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_site_component_ref_structure_type import (
    NameOfClassSiteComponentRefStructureType,
)
from .site_component_ref_structure import SiteComponentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestSpaceRefStructure(SiteComponentRefStructure):
    name_of_ref_class: NameOfClassSiteComponentRefStructureType = field(
        default=NameOfClassSiteComponentRefStructureType.POINT_OF_INTEREST_SPACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
