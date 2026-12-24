from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operator_action_definition import OperatorActionDefinition
from datexii.models.situation_record_versioned_reference_3 import (
    SituationRecordVersionedReference3,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class NonPredefinedAction:
    non_predefined_action_description: MultilingualString = field(
        metadata={
            "name": "nonPredefinedActionDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    non_predefined_action_id: str | None = field(
        default=None,
        metadata={
            "name": "nonPredefinedActionId",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        },
    )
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
    international_identifier: InternationalIdentifier = field(
        metadata={
            "name": "internationalIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    operator_action_definition: OperatorActionDefinition | None = field(
        default=None,
        metadata={
            "name": "operatorActionDefinition",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    non_predefined_action_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_nonPredefinedActionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
