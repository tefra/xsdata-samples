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
    name_of_ref_class: NameOfClassAssignmentRefStructureType = field(
        default=NameOfClassAssignmentRefStructureType.CUSTOMER_PURCHASE_PARAMETER_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
