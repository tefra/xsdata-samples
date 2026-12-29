from __future__ import annotations

from dataclasses import dataclass, field

from .generic_navigation_path_ref_structure import (
    GenericNavigationPathRefStructure,
)
from .name_of_class_site_navigation_path_ref_structure_type import (
    NameOfClassSiteNavigationPathRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteNavigationPathRefStructure(GenericNavigationPathRefStructure):
    """
    Type for reference to a SITE NAVIGATION PATH.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SiteNavigationPathRefStructure
    """

    name_of_ref_class: NameOfClassSiteNavigationPathRefStructureType = field(
        default=NameOfClassSiteNavigationPathRefStructureType.SITE_NAVIGATION_PATH,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
