from __future__ import annotations

from dataclasses import dataclass

from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareTableDummy(GroupOfEntitiesVersionStructure):
    """
    A grouping of prices that may be associated with a DISTANCE MATRIX
    ELEMENT, FARE STRUCTURE ELEMENT or other PRICEABLE OBJECT.
    """

    class Meta:
        name = "FareTable_Dummy"
        namespace = "http://www.netex.org.uk/netex"
