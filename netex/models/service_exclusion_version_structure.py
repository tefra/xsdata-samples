from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_version_structure import AssignmentVersionStructure
from .flexible_line_ref import FlexibleLineRef
from .journey_pattern_ref_structure import JourneyPatternRefStructure
from .journey_pattern_refs_rel_structure import JourneyPatternRefsRelStructure
from .line_ref import LineRef
from .scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceExclusionVersionStructure(AssignmentVersionStructure):
    """
    Type for SERVICE EXCLUSION.

    Attributes:
        excluding_journey_pattern_ref: JOURNEY PATTERN to which
            exclusion applies.
        start_point_ref: Starting stop point within JOURNEY PATTERN for
            exclusion.
        end_point_ref: Ending stop point within JOURNEY PATTERN for
            exclusion.
        excluded_journey_pattern_refs: Excluded other JOURNEY PATTERNs.
        line_ref:
    """

    class Meta:
        name = "ServiceExclusion_VersionStructure"

    excluding_journey_pattern_ref: JourneyPatternRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExcludingJourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "StartPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "EndPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    excluded_journey_pattern_refs: JourneyPatternRefsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "excludedJourneyPatternRefs",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    line_ref: FlexibleLineRef | LineRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FlexibleLineRef",
                    "type": FlexibleLineRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LineRef",
                    "type": LineRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
