from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_money_service_ref_structure_type import (
    NameOfClassMoneyServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MoneyServiceRefStructure(LocalServiceRefStructure):
    name_of_ref_class: NameOfClassMoneyServiceRefStructureType = field(
        default=NameOfClassMoneyServiceRefStructureType.MONEY_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
