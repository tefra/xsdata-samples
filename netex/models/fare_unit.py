from __future__ import annotations

from dataclasses import dataclass, field

from .fare_unit_version_structure import FareUnitVersionStructure
from .name_of_class import NameOfClass

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareUnit(FareUnitVersionStructure):
    """
    A factor influencing access rights definition or calculation of prices.

    Attributes:
        name_of_class: Name of Class of the ENTITY. Allows reflection.
            Fixed for each ENTITY type.
        id:
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    name_of_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfClass",
            "type": "Attribute",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
