from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activation_status import ActivationStatus
from datexii.models.condition_1 import Condition1
from datexii.models.controlled_zone_versioned_reference import (
    ControlledZoneVersionedReference,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class NonPredefinedConditionActivation(ActivationStatus):
    controlled_zone_reference: ControlledZoneVersionedReference = field(
        metadata={
            "name": "controlledZoneReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    condition: Condition1 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    non_predefined_condition_activation_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_nonPredefinedConditionActivationExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/controlledZone",
            },
        )
    )
