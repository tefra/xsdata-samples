from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_call_ref_structure_type import (
    NameOfClassCallRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CallRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to an ADDRESSED PLACE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CallRefStructure
    """

    name_of_ref_class: NameOfClassCallRefStructureType = field(
        default=NameOfClassCallRefStructureType.CALL,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
