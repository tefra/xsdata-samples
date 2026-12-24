from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class ActivationDelay:
    activation_delay: float = field(
        metadata={
            "name": "activationDelay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    deactivation_delay: float = field(
        metadata={
            "name": "deactivationDelay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    activation_delay_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_activationDelayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
