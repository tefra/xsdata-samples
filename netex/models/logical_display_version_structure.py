from __future__ import annotations

from dataclasses import dataclass, field

from .display_assignments_rel_structure import DisplayAssignmentsRelStructure
from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LogicalDisplayVersionStructure(DataManagedObjectStructure):
    """
    Type for a LOGICAL DISPLAY.

    Attributes:
        name: Name of LOGICAL DISPLAY.
        description: Description of LOGICAL DISPLAY.
        display_assignments: DISPLAY ASSIGNMENTs for LOGICAL DISPLAY.
    """

    class Meta:
        name = "LogicalDisplay_VersionStructure"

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
    display_assignments: DisplayAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "displayAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
