from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_hire_service_ref_structure_type import (
    NameOfClassHireServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class HireServiceRefStructure(LocalServiceRefStructure):
    name_of_ref_class: NameOfClassHireServiceRefStructureType = field(
        default=NameOfClassHireServiceRefStructureType.HIRE_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
