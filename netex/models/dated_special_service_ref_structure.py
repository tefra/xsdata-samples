from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_dated_special_service_ref_structure_type import (
    NameOfClassDatedSpecialServiceRefStructureType,
)
from .special_service_ref_structure import SpecialServiceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DatedSpecialServiceRefStructure(SpecialServiceRefStructure):
    """
    Type for a reference to a DATED SPECIAL SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DatedSpecialServiceRefStructure
    """

    name_of_ref_class: NameOfClassDatedSpecialServiceRefStructureType = field(
        default=NameOfClassDatedSpecialServiceRefStructureType.DATED_SPECIAL_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
