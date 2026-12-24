from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_capping_rule_price_ref_structure_type import (
    NameOfClassCappingRulePriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CappingRulePriceRefStructure(FarePriceRefStructure):
    name_of_ref_class: NameOfClassCappingRulePriceRefStructureType = field(
        default=NameOfClassCappingRulePriceRefStructureType.CAPPING_RULE_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
