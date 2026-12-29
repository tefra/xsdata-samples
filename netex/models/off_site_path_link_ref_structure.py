from __future__ import annotations

from dataclasses import dataclass, field

from .generic_path_link_ref_structure import GenericPathLinkRefStructure
from .name_of_class_off_site_path_link_ref_structure_type import (
    NameOfClassOffSitePathLinkRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OffSitePathLinkRefStructure(GenericPathLinkRefStructure):
    """
    Type for a reference to a OFF SITE PATH LINK.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OffSitePathLinkRefStructure
    """

    name_of_ref_class: NameOfClassOffSitePathLinkRefStructureType = field(
        default=NameOfClassOffSitePathLinkRefStructureType.OFF_SITE_PATH_LINK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
