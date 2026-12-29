from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RollingStockItemDummy(DataManagedObjectStructure):
    """
    A specific instance of an elementary unit of rolling stock (e.g.,
    railcar, wagon, locomotive).

    Its properties are given by a TRAIN ELEMENT TYPE.
    """

    class Meta:
        name = "RollingStockItem_Dummy"
        namespace = "http://www.netex.org.uk/netex"
