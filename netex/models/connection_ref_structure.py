from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_connection_ref_structure_type import (
    NameOfClassConnectionRefStructureType,
)
from .transfer_ref_structure import TransferRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ConnectionRefStructure(TransferRefStructure):
    """
    Type for a reference to a CONNECTION link.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ConnectionRefStructure
    """

    name_of_ref_class: NameOfClassConnectionRefStructureType = field(
        default=NameOfClassConnectionRefStructureType.CONNECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
