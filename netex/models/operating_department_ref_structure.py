from __future__ import annotations

from dataclasses import dataclass, field

from .department_ref_structure import DepartmentRefStructure
from .name_of_class_operating_department_ref_structure_type import (
    NameOfClassOperatingDepartmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperatingDepartmentRefStructure(DepartmentRefStructure):
    name_of_ref_class: NameOfClassOperatingDepartmentRefStructureType = field(
        default=NameOfClassOperatingDepartmentRefStructureType.OPERATING_DEPARTMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
