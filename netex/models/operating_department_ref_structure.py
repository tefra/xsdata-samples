from __future__ import annotations

from dataclasses import dataclass, field

from .department_ref_structure import DepartmentRefStructure
from .name_of_class_operating_department_ref_structure_type import (
    NameOfClassOperatingDepartmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperatingDepartmentRefStructure(DepartmentRefStructure):
    """
    Type for a reference to an OPERATING DEPARTMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OperatingDepartmentRefStructure
    """

    name_of_ref_class: NameOfClassOperatingDepartmentRefStructureType = field(
        default=NameOfClassOperatingDepartmentRefStructureType.OPERATING_DEPARTMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
