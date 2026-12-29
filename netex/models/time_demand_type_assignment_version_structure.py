from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_version_structure import AssignmentVersionStructure
from .group_of_timing_links_ref import GroupOfTimingLinksRef
from .time_demand_type_ref import TimeDemandTypeRef
from .timeband_ref import TimebandRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeDemandTypeAssignmentVersionStructure(AssignmentVersionStructure):
    """
    Type for TIME DEMAND TYPE ASSIGNMENT.
    """

    class Meta:
        name = "TimeDemandTypeAssignment_VersionStructure"

    time_demand_type_ref: TimeDemandTypeRef | None = field(
        default=None,
        metadata={
            "name": "TimeDemandTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    timeband_ref: TimebandRef | None = field(
        default=None,
        metadata={
            "name": "TimebandRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    group_of_timing_links_ref: GroupOfTimingLinksRef | None = field(
        default=None,
        metadata={
            "name": "GroupOfTimingLinksRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
