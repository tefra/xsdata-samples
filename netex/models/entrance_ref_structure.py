from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_entrance_ref_structure_type import (
    NameOfClassEntranceRefStructureType,
)
from .site_component_ref_structure import SiteComponentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntranceRefStructure(SiteComponentRefStructure):
    """
    Type for a reference to identifier of an ENTRANCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            EntranceRefStructure
    """

    name_of_ref_class: NameOfClassEntranceRefStructureType = field(
        default=NameOfClassEntranceRefStructureType.ENTRANCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
