from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_capabilities_structure import (
    AbstractCapabilitiesStructure,
)
from siri.models.capability_subscription_policy_structure import (
    CapabilitySubscriptionPolicyStructure,
)
from siri.models.filter_by_destination import FilterByDestination
from siri.models.filter_by_direction_ref import FilterByDirectionRef
from siri.models.filter_by_line_ref import FilterByLineRef
from siri.models.filter_by_monitoring_ref import FilterByMonitoringRef
from siri.models.monitoring_capability_access_control_structure import (
    MonitoringCapabilityAccessControlStructure,
)
from siri.models.stop_monitoring_capability_request_policy_structure import (
    StopMonitoringCapabilityRequestPolicyStructure,
)
from siri.models.stop_monitoring_detail_enumeration import (
    StopMonitoringDetailEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringServiceCapabilitiesStructure(
    AbstractCapabilitiesStructure
):
    """
    Type for Stop Monitoring Capabilities.

    :ivar topic_filtering: Available Filtering Capabilities.
    :ivar request_policy: Available Request Policy capabilities.
    :ivar subscription_policy: Available Subscription Policy
        capabilities.
    :ivar access_control: Available Optional Access control
        capabilities.
    :ivar response_features: Available Optional Response capabilities.
    """

    topic_filtering: (
        StopMonitoringServiceCapabilitiesStructure.TopicFiltering | None
    ) = field(
        default=None,
        metadata={
            "name": "TopicFiltering",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_policy: (
        StopMonitoringServiceCapabilitiesStructure.RequestPolicy | None
    ) = field(
        default=None,
        metadata={
            "name": "RequestPolicy",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    subscription_policy: CapabilitySubscriptionPolicyStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriptionPolicy",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    access_control: MonitoringCapabilityAccessControlStructure | None = field(
        default=None,
        metadata={
            "name": "AccessControl",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    response_features: (
        StopMonitoringServiceCapabilitiesStructure.ResponseFeatures | None
    ) = field(
        default=None,
        metadata={
            "name": "ResponseFeatures",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class TopicFiltering:
        """
        :ivar default_preview_interval: Default preview interval.
            Default is 60 minutes.
        :ivar by_start_time: Whether a start time other than now can be
            specified for preview interval. Default is 'true'.
        :ivar filter_by_monitoring_ref:
        :ivar filter_by_line_ref:
        :ivar filter_by_direction_ref:
        :ivar filter_by_destination:
        :ivar filter_by_visit_type: Whether results can be filtered by
            VistitType, e.g. arrivals, departures. Default True.
        """

        default_preview_interval: XmlDuration = field(
            default=XmlDuration("PT60M"),
            metadata={
                "name": "DefaultPreviewInterval",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_inclusive": XmlDuration("PT0S"),
            },
        )
        by_start_time: bool | None = field(
            default=None,
            metadata={
                "name": "ByStartTime",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )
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
        filter_by_destination: FilterByDestination | None = field(
            default=None,
            metadata={
                "name": "FilterByDestination",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        filter_by_visit_type: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByVisitType",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )

    @dataclass(kw_only=True)
    class RequestPolicy(StopMonitoringCapabilityRequestPolicyStructure):
        """
        :ivar has_detail_level: Whether Detail level filtering is
            supported. Default is ' false'.
        :ivar default_detail_level: Default Detail level if non
            specified on request. Default Normal.
        :ivar has_maximum_visits: Whether results can be limited to a
            maximum number. Default is 'true'.
        :ivar has_minimum_visits_per_line: Whether results can be
            limited to include a minimum number per LINE. Default is
            'true'.
        :ivar has_minimum_visits_per_via: Whether results can be limited
            to include a minimum numVIA (i.e. per JOURNEY PATTERN).
            (since SIRI 2.0). default is 'false'.
        :ivar has_number_of_onwards_calls: If system can return detailed
            calling pattern, whether a number of onwards calls to
            include can be specified. Default is 'false'.
        :ivar has_number_of_previous_calls: If system can return
            detailed calling pattern, whether a number of previouscalls
            to include can be specified. Default is 'false'.
        """

        has_detail_level: bool | None = field(
            default=None,
            metadata={
                "name": "HasDetailLevel",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )
        default_detail_level: StopMonitoringDetailEnumeration | None = field(
            default=None,
            metadata={
                "name": "DefaultDetailLevel",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "normal",
            },
        )
        has_maximum_visits: bool | None = field(
            default=None,
            metadata={
                "name": "HasMaximumVisits",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )
        has_minimum_visits_per_line: bool | None = field(
            default=None,
            metadata={
                "name": "HasMinimumVisitsPerLine",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )
        has_minimum_visits_per_via: bool | None = field(
            default=None,
            metadata={
                "name": "HasMinimumVisitsPerVia",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )
        has_number_of_onwards_calls: bool | None = field(
            default=None,
            metadata={
                "name": "HasNumberOfOnwardsCalls",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )
        has_number_of_previous_calls: bool | None = field(
            default=None,
            metadata={
                "name": "HasNumberOfPreviousCalls",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )

    @dataclass(kw_only=True)
    class ResponseFeatures:
        """
        :ivar has_line_notices: Whether result supports LINE events.
            Default is 'true'.
        :ivar has_situations: Whether result supports SITUATION
            REFERENCESs. Default is 'false'. (since SIRI 2.0)
        """

        has_line_notices: bool | None = field(
            default=None,
            metadata={
                "name": "HasLineNotices",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )
        has_situations: bool | None = field(
            default=None,
            metadata={
                "name": "HasSituations",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )
