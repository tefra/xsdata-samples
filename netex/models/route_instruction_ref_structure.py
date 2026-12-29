from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_route_instruction_ref_structure_type import (
    NameOfClassRouteInstructionRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RouteInstructionRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a ROUTE INSTRUCTION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RouteInstructionRefStructure
    """

    name_of_ref_class: NameOfClassRouteInstructionRefStructureType = field(
        default=NameOfClassRouteInstructionRefStructureType.ROUTE_INSTRUCTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
