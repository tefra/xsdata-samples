from __future__ import annotations

from dataclasses import dataclass, field

from .link_ref_structure import LinkRefStructure
from .name_of_class_route_link_ref_structure_type import (
    NameOfClassRouteLinkRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RouteLinkRefStructure(LinkRefStructure):
    """
    Type for a reference to a ROUTE LINK.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RouteLinkRefStructure
    """

    name_of_ref_class: NameOfClassRouteLinkRefStructureType = field(
        default=NameOfClassRouteLinkRefStructureType.ROUTE_LINK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
