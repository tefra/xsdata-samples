from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_capabilities_structure import (
    AbstractCapabilitiesStructure,
)
from siri.models.capability_access_control_structure import (
    CapabilityAccessControlStructure,
)
from siri.models.check_line_ref import CheckLineRef
from siri.models.check_monitoring_ref import CheckMonitoringRef
from siri.models.check_operator_ref import CheckOperatorRef
from siri.models.extensions_1 import Extensions1
from siri.models.filter_by_direction_ref import FilterByDirectionRef
from siri.models.filter_by_line_ref import FilterByLineRef
from siri.models.filter_by_monitoring_ref import FilterByMonitoringRef
from siri.models.stop_timetable_capability_request_policy_structure import (
    StopTimetableCapabilityRequestPolicyStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetableServiceCapabilitiesStructure(AbstractCapabilitiesStructure):
    """
    Type for Capabilities of Stop Timetable Service.

    :ivar topic_filtering: Available Filtering Capabilities.
    :ivar request_policy: Available request policy options.
    :ivar access_control: Access control that can be used.
    :ivar extensions:
    """

    topic_filtering: (
        StopTimetableServiceCapabilitiesStructure.TopicFiltering | None
    ) = field(
        default=None,
        metadata={
            "name": "TopicFiltering",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_policy: StopTimetableCapabilityRequestPolicyStructure | None = (
        field(
            default=None,
            metadata={
                "name": "RequestPolicy",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    access_control: (
        StopTimetableServiceCapabilitiesStructure.AccessControl | None
    ) = field(
        default=None,
        metadata={
            "name": "AccessControl",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class TopicFiltering:
        filter_by_monitoring_ref: FilterByMonitoringRef = field(
            metadata={
                "name": "FilterByMonitoringRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )
        filter_by_line_ref: FilterByLineRef = field(
            metadata={
                "name": "FilterByLineRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )
        filter_by_direction_ref: FilterByDirectionRef | None = field(
            default=None,
            metadata={
                "name": "FilterByDirectionRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )

    @dataclass(kw_only=True)
    class AccessControl(CapabilityAccessControlStructure):
        check_operator_ref: CheckOperatorRef | None = field(
            default=None,
            metadata={
                "name": "CheckOperatorRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        check_line_ref: CheckLineRef | None = field(
            default=None,
            metadata={
                "name": "CheckLineRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        check_monitoring_ref: CheckMonitoringRef | None = field(
            default=None,
            metadata={
                "name": "CheckMonitoringRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
