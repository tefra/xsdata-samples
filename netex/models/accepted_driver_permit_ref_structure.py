from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_accepted_driver_permit_ref_structure_type import (
    NameOfClassAcceptedDriverPermitRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AcceptedDriverPermitRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to an ACCEPTED DRIVER PERMIT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AcceptedDriverPermitRefStructure
    """

    name_of_ref_class: NameOfClassAcceptedDriverPermitRefStructureType = field(
        default=NameOfClassAcceptedDriverPermitRefStructureType.ACCEPTED_DRIVER_PERMIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
