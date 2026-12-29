from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_lost_property_service_ref_structure_type import (
    NameOfClassLostPropertyServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LostPropertyServiceRefStructure(LocalServiceRefStructure):
    """
    Type for a reference to an LOST PROPERTY SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            LostPropertyServiceRefStructure
    """

    name_of_ref_class: NameOfClassLostPropertyServiceRefStructureType = field(
        default=NameOfClassLostPropertyServiceRefStructureType.LOST_PROPERTY_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
