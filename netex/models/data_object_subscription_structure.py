from __future__ import annotations

from dataclasses import dataclass, field

from .abstract_subscription_structure import AbstractSubscriptionStructure
from .data_object_request import DataObjectRequest
from .extensions_1 import Extensions1
from .network_frame_subscription_policy_structure import (
    NetworkFrameSubscriptionPolicyStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DataObjectSubscriptionStructure(AbstractSubscriptionStructure):
    """
    Data type for Subscription Request for NeTEx Data Object Service.

    Attributes:
        data_object_request:
        subscription_policy: Policy to use when processing Network
            Subscriptions.
        extensions:
    """

    data_object_request: DataObjectRequest = field(
        metadata={
            "name": "DataObjectRequest",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    subscription_policy: NetworkFrameSubscriptionPolicyStructure | None = (
        field(
            default=None,
            metadata={
                "name": "SubscriptionPolicy",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
