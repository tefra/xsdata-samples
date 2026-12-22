from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_capabilities_structure import (
    AbstractCapabilitiesStructure,
)
from siri.models.capability_request_policy_structure import (
    CapabilityRequestPolicyStructure,
)
from siri.models.capability_subscription_policy_structure import (
    CapabilitySubscriptionPolicyStructure,
)
from siri.models.connection_capability_access_control_structure import (
    ConnectionCapabilityAccessControlStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.filter_by_connection_link_ref import FilterByConnectionLinkRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringServiceCapabilitiesStructure(
    AbstractCapabilitiesStructure
):
    """
    Type for Connection Monitoring Capabilities.

    :ivar topic_filtering: Filtering Capabilities.
    :ivar request_policy: Request Policy capabilities.
    :ivar subscription_policy: Subscription Policy capabilities.
    :ivar access_control: Optional Access control capabilities.
    :ivar extensions:
    """

    topic_filtering: (
        ConnectionMonitoringServiceCapabilitiesStructure.TopicFiltering | None
    ) = field(
        default=None,
        metadata={
            "name": "TopicFiltering",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_policy: (
        ConnectionMonitoringServiceCapabilitiesStructure.RequestPolicy | None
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
    access_control: ConnectionCapabilityAccessControlStructure | None = field(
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
        """
        :ivar default_preview_interval: Default preview horizon used.
        :ivar filter_by_connection_link_ref:
        :ivar filter_by_journey: Whether results can be filtered by
            journey.
        :ivar filter_by_time: Whether results can be filtered by time
            Filter of Connection. Default is ' true'.
        """

        default_preview_interval: XmlDuration | None = field(
            default=None,
            metadata={
                "name": "DefaultPreviewInterval",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_inclusive": XmlDuration("PT0S"),
            },
        )
        filter_by_connection_link_ref: FilterByConnectionLinkRef | None = (
            field(
                default=None,
                metadata={
                    "name": "FilterByConnectionLinkRef",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
        )
        filter_by_journey: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByJourney",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )
        filter_by_time: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByTime",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )

    @dataclass(kw_only=True)
    class RequestPolicy(CapabilityRequestPolicyStructure):
        """
        :ivar foreign_journeys_only: Whether only foreign journeys are
            included.
        """

        foreign_journeys_only: bool | None = field(
            default=None,
            metadata={
                "name": "ForeignJourneysOnly",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )
