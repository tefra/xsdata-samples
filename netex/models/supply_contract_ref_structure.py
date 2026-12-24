from __future__ import annotations

from dataclasses import dataclass, field

from .contract_ref_structure import ContractRefStructure
from .name_of_class_contract_ref_structure_type import (
    NameOfClassContractRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SupplyContractRefStructure(ContractRefStructure):
    name_of_ref_class: NameOfClassContractRefStructureType | None = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
