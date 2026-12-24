from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_transfer_restriction_ref_structure_type import (
    NameOfClassTransferRestrictionRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransferRestrictionRefStructure(AssignmentRefStructure):
    name_of_ref_class: NameOfClassTransferRestrictionRefStructureType = field(
        default=NameOfClassTransferRestrictionRefStructureType.TRANSFER_RESTRICTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
