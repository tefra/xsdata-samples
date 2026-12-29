from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_accountable_element_ref_structure_type import (
    NameOfClassAccountableElementRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccountableElementRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to an ACCOUNTABLE ELEMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AccountableElementRefStructure
    """

    name_of_ref_class: NameOfClassAccountableElementRefStructureType = field(
        default=NameOfClassAccountableElementRefStructureType.ACCOUNTABLE_ELEMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
