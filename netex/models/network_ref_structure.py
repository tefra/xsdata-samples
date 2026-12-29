from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_lines_ref_structure import GroupOfLinesRefStructure
from .name_of_class_network_ref_structure_type import (
    NameOfClassNetworkRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NetworkRefStructure(GroupOfLinesRefStructure):
    """
    Type for a reference to a NETWORK.

    Attributes:
        name_of_ref_class: Automatic reference class for
            NetworkRefStructure
    """

    name_of_ref_class: NameOfClassNetworkRefStructureType = field(
        default=NameOfClassNetworkRefStructureType.NETWORK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
