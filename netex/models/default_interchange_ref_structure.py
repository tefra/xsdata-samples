from __future__ import annotations

from dataclasses import dataclass, field

from .interchange_ref_structure import InterchangeRefStructure
from .name_of_class_default_interchange_ref_structure_type import (
    NameOfClassDefaultInterchangeRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DefaultInterchangeRefStructure(InterchangeRefStructure):
    name_of_ref_class: NameOfClassDefaultInterchangeRefStructureType = field(
        default=NameOfClassDefaultInterchangeRefStructureType.DEFAULT_INTERCHANGE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
