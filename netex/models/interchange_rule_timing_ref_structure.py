from __future__ import annotations

from dataclasses import dataclass, field

from .journey_timing_ref_structure import JourneyTimingRefStructure
from .name_of_class_interchange_rule_timing_ref_structure_type import (
    NameOfClassInterchangeRuleTimingRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class InterchangeRuleTimingRefStructure(JourneyTimingRefStructure):
    name_of_ref_class: NameOfClassInterchangeRuleTimingRefStructureType = field(
        default=NameOfClassInterchangeRuleTimingRefStructureType.INTERCHANGE_RULE_TIMING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
