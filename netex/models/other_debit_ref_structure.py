from __future__ import annotations

from dataclasses import dataclass, field

from .fare_debit_ref_structure import FareDebitRefStructure
from .name_of_class_other_debit_ref_structure_type import (
    NameOfClassOtherDebitRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OtherDebitRefStructure(FareDebitRefStructure):
    name_of_ref_class: NameOfClassOtherDebitRefStructureType = field(
        default=NameOfClassOtherDebitRefStructureType.OTHER_DEBIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
