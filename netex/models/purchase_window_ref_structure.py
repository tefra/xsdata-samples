from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_purchase_window_ref_structure_type import (
    NameOfClassPurchaseWindowRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PurchaseWindowRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a PURCHASE WINDOW PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PurchaseWindowRefStructure
    """

    name_of_ref_class: NameOfClassPurchaseWindowRefStructureType = field(
        default=NameOfClassPurchaseWindowRefStructureType.PURCHASE_WINDOW,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
