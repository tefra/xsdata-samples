from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_routing_constraint_zone_ref_structure_type import (
    NameOfClassRoutingConstraintZoneRefStructureType,
)
from .zone_ref_structure import ZoneRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoutingConstraintZoneRefStructure(ZoneRefStructure):
    """
    Type for a reference to a ROUTING CONSTRAINT ZONE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RoutingConstraintZoneRefStructure
    """

    name_of_ref_class: NameOfClassRoutingConstraintZoneRefStructureType = field(
        default=NameOfClassRoutingConstraintZoneRefStructureType.ROUTING_CONSTRAINT_ZONE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
