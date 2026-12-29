from __future__ import annotations

from dataclasses import dataclass, field

from .generic_path_junction_ref_structure import (
    GenericPathJunctionRefStructure,
)
from .name_of_class_place_ref_structure_type import (
    NameOfClassPlaceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SitePathJunctionRefStructure(GenericPathJunctionRefStructure):
    """
    Type for a reference to a SITE PATH JUNCTION.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassPlaceRefStructureType = field(
        default=NameOfClassPlaceRefStructureType.SITE_PATH_JUNCTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
