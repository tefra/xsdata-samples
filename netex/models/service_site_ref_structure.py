from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_service_site_ref_structure_type import (
    NameOfClassServiceSiteRefStructureType,
)
from .site_ref_structure import SiteRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceSiteRefStructure(SiteRefStructure):
    """
    Type for identifier of a SERVICE SITE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServiceSiteRefStructure
    """

    name_of_ref_class: NameOfClassServiceSiteRefStructureType = field(
        default=NameOfClassServiceSiteRefStructureType.SERVICE_SITE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
