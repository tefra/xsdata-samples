from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .abstract_subscription_request_structure import (
    AbstractSubscriptionRequestStructure,
)
from .data_object_subscription_request import DataObjectSubscriptionRequest

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SubscriptionRequestStructure(AbstractSubscriptionRequestStructure):
    """
    Type for SIRI Subscription Request.
    """

    data_object_subscription_request: Sequence[
        DataObjectSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "DataObjectSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
