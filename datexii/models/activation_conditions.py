from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activation_delay import ActivationDelay
from datexii.models.condition_3 import Condition3
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class ActivationConditions:
    automatically_approved: bool | None = field(
        default=None,
        metadata={
            "name": "automaticallyApproved",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    automatically_implemented: bool | None = field(
        default=None,
        metadata={
            "name": "automaticallyImplemented",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    automatically_deactivated: bool | None = field(
        default=None,
        metadata={
            "name": "automaticallyDeactivated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    activation_delay: ActivationDelay | None = field(
        default=None,
        metadata={
            "name": "activationDelay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    activation_trigger: Condition3 | None = field(
        default=None,
        metadata={
            "name": "activationTrigger",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    deactivation_trigger: Condition3 | None = field(
        default=None,
        metadata={
            "name": "deactivationTrigger",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    activation_conditions_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_activationConditionsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
