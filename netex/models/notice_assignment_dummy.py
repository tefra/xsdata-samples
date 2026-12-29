from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NoticeAssignmentDummy(DataManagedObjectStructure):
    """
    Dummy abstract NOTICE ASSIGNMENT.
    """

    class Meta:
        name = "NoticeAssignment_Dummy"
        namespace = "http://www.netex.org.uk/netex"
