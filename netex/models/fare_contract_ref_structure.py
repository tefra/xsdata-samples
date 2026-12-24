from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_contract_ref_structure_type import (
    NameOfClassFareContractRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareContractRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassFareContractRefStructureType = field(
        default=NameOfClassFareContractRefStructureType.FARE_CONTRACT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
