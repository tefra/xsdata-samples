from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CapabilitySubscriptionPolicyStructure:
    """
    Type for Common Subscription capabilities.

    Attributes:
        has_incremental_updates: Whether incremental updates can be
            specified for updates Default is ' true'.
        has_change_sensitivity: Whether change threshold can be
            specified for updates. Default is 'true'.
    """

    has_incremental_updates: bool | None = field(
        default=None,
        metadata={
            "name": "HasIncrementalUpdates",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    has_change_sensitivity: bool | None = field(
        default=None,
        metadata={
            "name": "HasChangeSensitivity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
