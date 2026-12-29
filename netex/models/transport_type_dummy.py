from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransportTypeDummy(DataManagedObjectStructure):
    """
    Dummy type to work around SG limitations.
    """

    class Meta:
        name = "TransportType_Dummy"
        namespace = "http://www.netex.org.uk/netex"
