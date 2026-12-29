from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_site_structure_ref_structure_type import (
    NameOfClassSiteStructureRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteStructureRefStructure(VersionOfObjectRefStructure):
    """
    Type for identifier of a SITE STRUCTURE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SiteStructureRefStructure
    """

    name_of_ref_class: NameOfClassSiteStructureRefStructureType = field(
        default=NameOfClassSiteStructureRefStructureType.SITE_STRUCTURE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
