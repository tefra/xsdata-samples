from __future__ import annotations

from dataclasses import dataclass, field

from .abstract_capabilities_structure import AbstractCapabilitiesStructure
from .data_object_capability_request_policy_structure import (
    DataObjectCapabilityRequestPolicyStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DataObjectServiceCapabilitiesStructure(AbstractCapabilitiesStructure):
    """
    Type for DATA OBJECT Capabilities.

    This is a stub - needs developing .

    Attributes:
        topic_filtering: Available Filtering Capabilities.
        request_policy: Available Request Policy capabilities.
        subscription_policy: Available Subscription Policy capabilities.
        response_features: Available Optional Response capabilities.
    """

    topic_filtering: (
        DataObjectServiceCapabilitiesStructure.TopicFiltering | None
    ) = field(
        default=None,
        metadata={
            "name": "TopicFiltering",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    request_policy: DataObjectCapabilityRequestPolicyStructure | None = field(
        default=None,
        metadata={
            "name": "RequestPolicy",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    subscription_policy: (
        DataObjectServiceCapabilitiesStructure.SubscriptionPolicy | None
    ) = field(
        default=None,
        metadata={
            "name": "SubscriptionPolicy",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    response_features: object | None = field(
        default=None,
        metadata={
            "name": "ResponseFeatures",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

    @dataclass(kw_only=True)
    class TopicFiltering:
        """
        Attributes:
            filter_by_frame: Whether results can be filtered by
                VistitType, e.g. arrivals, departures. Default True.
        """

        filter_by_frame: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByFrame",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "empty_value": "true",
            },
        )

    @dataclass(kw_only=True)
    class SubscriptionPolicy:
        """
        Attributes:
            has_incremental_updates: Whether incremental updates can be
                specified for updates Default is ' true'.
        """

        has_incremental_updates: bool | None = field(
            default=None,
            metadata={
                "name": "HasIncrementalUpdates",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "empty_value": "true",
            },
        )
