from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareProductDummy(DataManagedObjectStructure):
    """
    An immaterial marketable element (access rights, discount rights etc),
    specific to a CHARGING MOMENT.
    """

    class Meta:
        name = "FareProduct_Dummy"
        namespace = "http://www.netex.org.uk/netex"
