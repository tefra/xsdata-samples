from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_blacklist_ref_structure_type import (
    NameOfClassBlacklistRefStructureType,
)
from .security_list_ref_structure import SecurityListRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BlacklistRefStructure(SecurityListRefStructure):
    name_of_ref_class: NameOfClassBlacklistRefStructureType = field(
        default=NameOfClassBlacklistRefStructureType.BLACKLIST,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
