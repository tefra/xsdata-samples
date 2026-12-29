from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AssignmentVersionStructureDummy(DataManagedObjectStructure):
    """
    Type for ASSIGNMENT.

    Attributes:
        name: Name of ASSIGNMENT.
        description: Description of ASSIGNMENT.
        order: Order in which to show an ASSIGNMENT. In some rare cases
            order makes no sense. The convention should be that
            order="1" is set then for all elements. -v2.0
    """

    class Meta:
        name = "Assignment_VersionStructure_Dummy"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
