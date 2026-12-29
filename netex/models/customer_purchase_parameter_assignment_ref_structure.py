from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_assignment_ref_structure_type import (
    NameOfClassAssignmentRefStructureType,
)
from .validity_parameter_assignment_ref_structure import (
    ValidityParameterAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerPurchaseParameterAssignmentRefStructure(
    ValidityParameterAssignmentRefStructure
):
    """
    Type for Reference to a CUSTOMER PURCHASE PARAMETER.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassAssignmentRefStructureType = field(
        default=NameOfClassAssignmentRefStructureType.CUSTOMER_PURCHASE_PARAMETER_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
