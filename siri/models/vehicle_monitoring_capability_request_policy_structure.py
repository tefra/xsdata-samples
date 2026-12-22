from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capability_request_policy_structure import (
    CapabilityRequestPolicyStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringCapabilityRequestPolicyStructure(
    CapabilityRequestPolicyStructure
):
    """
    Type for capability request policy.

    :ivar has_references: Whether results should return references.
    :ivar has_names: Whether results should return references.
    """

    has_references: bool | None = field(
        default=None,
        metadata={
            "name": "HasReferences",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    has_names: bool | None = field(
        default=None,
        metadata={
            "name": "HasNames",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
