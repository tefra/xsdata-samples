from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activation_status import ActivationStatus
from datexii.models.controlled_zone_versioned_reference import (
    ControlledZoneVersionedReference,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.predefined_condition_versioned_reference_2 import (
    PredefinedConditionVersionedReference2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class PredefinedConditionActivation(ActivationStatus):
    controlled_zone_reference: ControlledZoneVersionedReference = field(
        metadata={
            "name": "controlledZoneReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    predefined_condition_reference: PredefinedConditionVersionedReference2 = (
        field(
            metadata={
                "name": "predefinedConditionReference",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/controlledZone",
            }
        )
    )
    predefined_condition_activation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_predefinedConditionActivationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
