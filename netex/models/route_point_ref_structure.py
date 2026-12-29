from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_route_point_ref_structure_type import (
    NameOfClassRoutePointRefStructureType,
)
from .point_ref_structure import PointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoutePointRefStructure(PointRefStructure):
    """
    Type for a reference to a ROUTE POINT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RoutePointRefStructure
    """

    name_of_ref_class: NameOfClassRoutePointRefStructureType = field(
        default=NameOfClassRoutePointRefStructureType.ROUTE_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
