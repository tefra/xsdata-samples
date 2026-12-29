from __future__ import annotations

from dataclasses import dataclass, field

from .link_sequence_ref_structure import LinkSequenceRefStructure
from .name_of_class_route_ref_structure_type import (
    NameOfClassRouteRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RouteRefStructure(LinkSequenceRefStructure):
    """
    Type for a reference to a ROUTE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RouteRefStructure
    """

    name_of_ref_class: NameOfClassRouteRefStructureType = field(
        default=NameOfClassRouteRefStructureType.ROUTE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
