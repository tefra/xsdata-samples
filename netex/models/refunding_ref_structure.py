from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_refunding_ref_structure_type import (
    NameOfClassRefundingRefStructureType,
)
from .reselling_ref_structure import ResellingRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RefundingRefStructure(ResellingRefStructure):
    """
    Type for Reference to a REFUNDING USAGE PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RefundingRefStructure
    """

    name_of_ref_class: NameOfClassRefundingRefStructureType = field(
        default=NameOfClassRefundingRefStructureType.REFUNDING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
