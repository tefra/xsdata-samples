from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_taxi_stand_ref_structure_type import (
    NameOfClassTaxiStandRefStructureType,
)
from .quay_ref_structure import QuayRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiStandRefStructure(QuayRefStructure):
    name_of_ref_class: NameOfClassTaxiStandRefStructureType = field(
        default=NameOfClassTaxiStandRefStructureType.TAXI_STAND,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
