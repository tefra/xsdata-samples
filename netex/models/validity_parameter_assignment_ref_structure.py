from __future__ import annotations

from dataclasses import dataclass, field

from .access_right_parameter_assignment_ref_structure import (
    AccessRightParameterAssignmentRefStructure,
)
from .name_of_class_assignment_ref_structure_type import (
    NameOfClassAssignmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValidityParameterAssignmentRefStructure(
    AccessRightParameterAssignmentRefStructure
):
    """
    Type for Reference to a VALIDITY PARAMETER.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassAssignmentRefStructureType = field(
        default=NameOfClassAssignmentRefStructureType.VALIDITY_PARAMETER_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
