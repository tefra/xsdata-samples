from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AssignmentDummy(DataManagedObjectStructure):
    """
    Dummy Abstract Assignment.

    An Assignment assigns a property to an other element. It has a name and
    an order.
    """

    class Meta:
        name = "Assignment_Dummy"
        namespace = "http://www.netex.org.uk/netex"
