from __future__ import annotations

from dataclasses import dataclass

from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfEntitiesRefDummy(VersionOfObjectRefStructure):
    """
    Reference to a GROUP OF ENTITies.
    """

    class Meta:
        name = "GroupOfEntitiesRef_Dummy"
        namespace = "http://www.netex.org.uk/netex"
