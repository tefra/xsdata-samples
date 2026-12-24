from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_access_ref_structure_type import (
    NameOfClassAccessRefStructureType,
)
from .transfer_ref_structure import TransferRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessRefStructure(TransferRefStructure):
    name_of_ref_class: NameOfClassAccessRefStructureType = field(
        default=NameOfClassAccessRefStructureType.ACCESS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
