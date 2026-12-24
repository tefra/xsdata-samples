from __future__ import annotations

from dataclasses import dataclass, field

from .connection_ref_structure import ConnectionRefStructure
from .name_of_class_default_connection_ref_structure_type import (
    NameOfClassDefaultConnectionRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DefaultConnectionRefStructure(ConnectionRefStructure):
    name_of_ref_class: NameOfClassDefaultConnectionRefStructureType = field(
        default=NameOfClassDefaultConnectionRefStructureType.DEFAULT_CONNECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
