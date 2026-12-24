from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_fare_contract_entry_version_structure import (
    TypeOfFareContractEntryVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFareContractEntry(TypeOfFareContractEntryVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
