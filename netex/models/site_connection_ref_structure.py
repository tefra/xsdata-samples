from __future__ import annotations

from dataclasses import dataclass, field

from .connection_ref_structure import ConnectionRefStructure
from .name_of_class_site_connection_ref_structure_type import (
    NameOfClassSiteConnectionRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteConnectionRefStructure(ConnectionRefStructure):
    """
    Type for a reference to a SITE CONNECTION link.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SiteConnectionRefStructure
    """

    name_of_ref_class: NameOfClassSiteConnectionRefStructureType = field(
        default=NameOfClassSiteConnectionRefStructureType.SITE_CONNECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
