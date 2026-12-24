from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.action_definition_versioned_reference import (
    ActionDefinitionVersionedReference,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.situation_record_versioned_reference_3 import (
    SituationRecordVersionedReference3,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class PredefinedAction:
    action_implementing_situation_record: (
        SituationRecordVersionedReference3 | None
    ) = field(
        default=None,
        metadata={
            "name": "actionImplementingSituationRecord",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    predefined_action_reference: ActionDefinitionVersionedReference = field(
        metadata={
            "name": "predefinedActionReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    predefined_action_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_predefinedActionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
