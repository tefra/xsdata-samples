from __future__ import annotations

from dataclasses import dataclass, field

from .fare_debit_ref_structure import FareDebitRefStructure
from .name_of_class_offence_debit_ref_structure_type import (
    NameOfClassOffenceDebitRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OffenceDebitRefStructure(FareDebitRefStructure):
    """
    Type for Reference to a OFFENCE DEBIT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OffenceDebitRefStructure
    """

    name_of_ref_class: NameOfClassOffenceDebitRefStructureType = field(
        default=NameOfClassOffenceDebitRefStructureType.OFFENCE_DEBIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
