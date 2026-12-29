from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_catering_service_ref_structure_type import (
    NameOfClassCateringServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CateringServiceRefStructure(LocalServiceRefStructure):
    """
    Type for a reference to an CATERING SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CateringServiceRefStructure
    """

    name_of_ref_class: NameOfClassCateringServiceRefStructureType = field(
        default=NameOfClassCateringServiceRefStructureType.CATERING_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
