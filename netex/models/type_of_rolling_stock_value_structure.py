from __future__ import annotations

from dataclasses import dataclass

from .type_of_entity_version_structure import TypeOfEntityVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfRollingStockValueStructure(TypeOfEntityVersionStructure):
    """
    Type for a TYPE OF ROLLING STOCK. +v2.0.
    """

    class Meta:
        name = "TypeOfRollingStock_ValueStructure"
