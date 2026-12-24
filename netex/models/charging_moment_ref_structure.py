from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_charging_moment_ref_structure_type import (
    NameOfClassChargingMomentRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ChargingMomentRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassChargingMomentRefStructureType = field(
        default=NameOfClassChargingMomentRefStructureType.CHARGING_MOMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
