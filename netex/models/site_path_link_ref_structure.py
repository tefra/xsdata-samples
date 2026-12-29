from __future__ import annotations

from dataclasses import dataclass, field

from .generic_path_link_ref_structure import GenericPathLinkRefStructure
from .name_of_class_site_path_link_ref_structure_type import (
    NameOfClassSitePathLinkRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SitePathLinkRefStructure(GenericPathLinkRefStructure):
    """
    Type for a reference to a SITE PATH LINK.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SitePathLinkRefStructure
    """

    name_of_ref_class: NameOfClassSitePathLinkRefStructureType = field(
        default=NameOfClassSitePathLinkRefStructureType.SITE_PATH_LINK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
