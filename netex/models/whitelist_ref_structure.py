from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_whitelist_ref_structure_type import (
    NameOfClassWhitelistRefStructureType,
)
from .security_list_ref_structure import SecurityListRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class WhitelistRefStructure(SecurityListRefStructure):
    """
    Type for Reference to a WHITELIST.

    Attributes:
        name_of_ref_class: Automatic reference class for
            WhitelistRefStructure
    """

    name_of_ref_class: NameOfClassWhitelistRefStructureType = field(
        default=NameOfClassWhitelistRefStructureType.WHITELIST,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
