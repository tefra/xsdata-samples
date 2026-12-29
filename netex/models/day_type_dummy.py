from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DayTypeDummy(DataManagedObjectStructure):
    """
    Dummy Supertype for DAY TYPE.
    """

    class Meta:
        name = "DayType_Dummy"
        namespace = "http://www.netex.org.uk/netex"
