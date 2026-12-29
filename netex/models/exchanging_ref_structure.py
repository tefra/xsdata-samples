from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_exchanging_ref_structure_type import (
    NameOfClassExchangingRefStructureType,
)
from .reselling_ref_structure import ResellingRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ExchangingRefStructure(ResellingRefStructure):
    """
    Type for Reference to a EXCHANGING USAGE PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ExchangingRefStructure
    """

    name_of_ref_class: NameOfClassExchangingRefStructureType = field(
        default=NameOfClassExchangingRefStructureType.EXCHANGING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
