from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_retail_service_ref_structure_type import (
    NameOfClassRetailServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RetailServiceRefStructure(LocalServiceRefStructure):
    """
    Type for a reference to an RETAIL SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RetailServiceRefStructure
    """

    name_of_ref_class: NameOfClassRetailServiceRefStructureType = field(
        default=NameOfClassRetailServiceRefStructureType.RETAIL_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
