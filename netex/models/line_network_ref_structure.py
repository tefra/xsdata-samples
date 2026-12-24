from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_line_network_ref_structure_type import (
    NameOfClassLineNetworkRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LineNetworkRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassLineNetworkRefStructureType = field(
        default=NameOfClassLineNetworkRefStructureType.LINE_NETWORK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
