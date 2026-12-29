from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_department_ref_structure_type import (
    NameOfClassDepartmentRefStructureType,
)
from .organisation_part_ref_structure import OrganisationPartRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DepartmentRefStructure(OrganisationPartRefStructure):
    """
    Type for Reference to a DEPARTMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DepartmentRefStructure
    """

    name_of_ref_class: NameOfClassDepartmentRefStructureType = field(
        default=NameOfClassDepartmentRefStructureType.DEPARTMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
