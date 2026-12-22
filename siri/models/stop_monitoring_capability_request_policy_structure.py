from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capability_request_policy_structure import (
    CapabilityRequestPolicyStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringCapabilityRequestPolicyStructure(
    CapabilityRequestPolicyStructure
):
    """
    Type for Monitoring Service Capability Request Policy.

    :ivar use_references: Whether results can return references for
        stops. Default is 'true'.
    :ivar use_names: Whether results can return names for stop.
    """

    use_references: bool | None = field(
        default=None,
        metadata={
            "name": "UseReferences",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    use_names: bool | None = field(
        default=None,
        metadata={
            "name": "UseNames",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
