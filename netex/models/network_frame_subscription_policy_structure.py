from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NetworkFrameSubscriptionPolicyStructure:
    """
    Data type for Subscription Request for NeTEx Data Object Service.

    Attributes:
        incremental_updates: Whether the producer should return the
            complete set of current data, or only provide updates to the
            last data returned, i.e. additions, modifications and
            deletions. If false each subscription response will contain
            the full information as specified in this request.
    """

    incremental_updates: bool | None = field(
        default=None,
        metadata={
            "name": "IncrementalUpdates",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
