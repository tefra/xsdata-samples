from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_site_frame_ref_structure_type import (
    NameOfClassSiteFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteFrameRefStructure(VersionFrameRefStructure):
    """
    Type for a reference to a SITE FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SiteFrameRefStructure
    """

    name_of_ref_class: NameOfClassSiteFrameRefStructureType = field(
        default=NameOfClassSiteFrameRefStructureType.SITE_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
