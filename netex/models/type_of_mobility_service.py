from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_mobility_service_value_structure import (
    TypeOfMobilityServiceValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfMobilityService(TypeOfMobilityServiceValueStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
