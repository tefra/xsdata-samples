from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_contact_ref_structure_type import (
    NameOfClassContactRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ContactRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a CONTACT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ContactRefStructure
    """

    name_of_ref_class: NameOfClassContactRefStructureType = field(
        default=NameOfClassContactRefStructureType.CONTACT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
