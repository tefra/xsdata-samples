from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_fare_table_version_structure import (
    TypeOfFareTableVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFareTable(TypeOfFareTableVersionStructure):
    """
    Category of FARE TABLE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
