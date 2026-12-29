from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UsageParameterDummy(DataManagedObjectStructure):
    """
    Dummy Supertype: A parameter used to specify the use of a fare system.
    """

    class Meta:
        name = "UsageParameter_Dummy"
        namespace = "http://www.netex.org.uk/netex"
