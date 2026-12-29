from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)
from .notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from .single_journey_refs_rel_structure import SingleJourneyRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfSingleJourneysVersionStructure(GroupOfEntitiesVersionStructure):
    """
    Type for a GROUP OF SINGLE JOURNEYs.

    Attributes:
        members: Services in GROUP.
        notice_assignments: NOTICEs relevant for the whole GROUP OF
            SINGLE JOURNEYs.
    """

    class Meta:
        name = "GroupOfSingleJourneys_VersionStructure"

    members: SingleJourneyRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    notice_assignments: NoticeAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "noticeAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
