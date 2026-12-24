from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_assistance_service_ref_structure_type import (
    NameOfClassAssistanceServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AssistanceServiceRefStructure(LocalServiceRefStructure):
    name_of_ref_class: NameOfClassAssistanceServiceRefStructureType = field(
        default=NameOfClassAssistanceServiceRefStructureType.ASSISTANCE_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
