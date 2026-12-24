from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_version_structure_dummy import AssignmentVersionStructureDummy

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AssignmentVersionStructure(AssignmentVersionStructureDummy):
    class Meta:
        name = "Assignment_VersionStructure"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
