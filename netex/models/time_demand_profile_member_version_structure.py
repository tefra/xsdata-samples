from __future__ import annotations

from dataclasses import dataclass, field

from .group_member_versioned_child_structure import (
    GroupMemberVersionedChildStructure,
)
from .journey_pattern_run_time import JourneyPatternRunTime
from .multilingual_string import MultilingualString
from .time_demand_type_ref import TimeDemandTypeRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeDemandProfileMemberVersionStructure(
    GroupMemberVersionedChildStructure
):
    """
    Type for TIME DEMAND PROFILE Member.

    Attributes:
        name: Name of TIME DEMAND PROFILE MEMBER.
        time_demand_type_ref:
        journey_pattern_run_time:
    """

    class Meta:
        name = "TimeDemandProfileMember_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    time_demand_type_ref: TimeDemandTypeRef | None = field(
        default=None,
        metadata={
            "name": "TimeDemandTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journey_pattern_run_time: JourneyPatternRunTime | None = field(
        default=None,
        metadata={
            "name": "JourneyPatternRunTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
