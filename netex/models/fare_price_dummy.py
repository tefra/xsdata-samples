from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import VersionedChildStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FarePriceDummy(VersionedChildStructure):
    """
    Dummy Abstract PRICE.
    """

    class Meta:
        name = "FarePrice_Dummy"
        namespace = "http://www.netex.org.uk/netex"
