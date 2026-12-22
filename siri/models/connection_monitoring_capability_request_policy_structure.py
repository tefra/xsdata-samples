from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capability_request_policy_structure import (
    CapabilityRequestPolicyStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringCapabilityRequestPolicyStructure(
    CapabilityRequestPolicyStructure
):
    """
    Type for Connection Monitoring Capability Request Policy.

    :ivar foreign_journeys_only: Whether results returns foreign
        journeys only.
    """

    foreign_journeys_only: bool | None = field(
        default=None,
        metadata={
            "name": "ForeignJourneysOnly",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
