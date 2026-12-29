from __future__ import annotations

from dataclasses import dataclass, field

from .booking_policy_ref_structure import BookingPolicyRefStructure
from .name_of_class_cancelling_ref_structure_type import (
    NameOfClassCancellingRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CancellingRefStructure(BookingPolicyRefStructure):
    """
    Type for Reference to a CANCELLING USAGE PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CancellingRefStructure
    """

    name_of_ref_class: NameOfClassCancellingRefStructureType = field(
        default=NameOfClassCancellingRefStructureType.CANCELLING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
