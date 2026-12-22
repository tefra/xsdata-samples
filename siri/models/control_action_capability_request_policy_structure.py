from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capability_request_policy_structure import (
    CapabilityRequestPolicyStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionCapabilityRequestPolicyStructure(
    CapabilityRequestPolicyStructure
):
    """
    Type for Monitoring Service Capability Request Policy.

    :ivar has_driver_messages: Whether results can return Driver
        Messages. Default is 'false'.
    :ivar has_vehicle_detectings: Whether results can return Vehicle
        Detectings. Default is 'false'.
    """

    has_driver_messages: bool | None = field(
        default=None,
        metadata={
            "name": "HasDriverMessages",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    has_vehicle_detectings: bool | None = field(
        default=None,
        metadata={
            "name": "HasVehicleDetectings",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
