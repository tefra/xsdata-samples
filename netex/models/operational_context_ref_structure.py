from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_operational_context_ref_structure_type import (
    NameOfClassOperationalContextRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperationalContextRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to an OPERATIONAL CONTEXT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OperationalContextRefStructure
    """

    name_of_ref_class: NameOfClassOperationalContextRefStructureType = field(
        default=NameOfClassOperationalContextRefStructureType.OPERATIONAL_CONTEXT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
