from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_capabilities_structure import (
    AbstractCapabilitiesStructure,
)
from siri.models.capability_subscription_policy_structure import (
    CapabilitySubscriptionPolicyStructure,
)
from siri.models.control_action_capability_request_policy_structure import (
    ControlActionCapabilityRequestPolicyStructure,
)
from siri.models.filter_by_line_ref import FilterByLineRef
from siri.models.monitoring_capability_access_control_structure import (
    MonitoringCapabilityAccessControlStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionServiceCapabilitiesStructure(AbstractCapabilitiesStructure):
    """
    Type for Control Action Capabilities.

    :ivar topic_filtering: Available Filtering Capabilities.
    :ivar request_policy: Available Request Policy capabilities.
    :ivar subscription_policy: Available Subscription Policy
        capabilities.
    :ivar access_control: Available Optional Access control
        capabilities.
    :ivar response_features: Available Optional Response capabilities.
    """

    topic_filtering: (
        ControlActionServiceCapabilitiesStructure.TopicFiltering | None
    ) = field(
        default=None,
        metadata={
            "name": "TopicFiltering",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_policy: (
        ControlActionServiceCapabilitiesStructure.RequestPolicy | None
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
        ControlActionServiceCapabilitiesStructure.ResponseFeatures | None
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
        :ivar filter_by_mode: Whether results can be filtered by
            Network. Default True.
        :ivar filter_by_network_ref: Whether results can be filtered by
            Network. Default True.
        :ivar filter_by_line_ref:
        """

        default_preview_interval: XmlDuration | None = field(
            default=None,
            metadata={
                "name": "DefaultPreviewInterval",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "PT60M",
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
        filter_by_mode: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByMode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )
        filter_by_network_ref: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByNetworkRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )
        filter_by_line_ref: FilterByLineRef | None = field(
            default=None,
            metadata={
                "name": "FilterByLineRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )

    @dataclass(kw_only=True)
    class RequestPolicy(ControlActionCapabilityRequestPolicyStructure):
        """
        :ivar has_maximum_control_actions: Whether results can be
            limited to a maximum number. Default is 'true'.
        """

        has_maximum_control_actions: bool | None = field(
            default=None,
            metadata={
                "name": "HasMaximumControlActions",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )

    @dataclass(kw_only=True)
    class ResponseFeatures:
        """
        :ivar has_situations: Whether result supports SITUATION
            REFERENCESs. Default is 'false'. +SIRI v2.0
        """

        has_situations: bool | None = field(
            default=None,
            metadata={
                "name": "HasSituations",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )
