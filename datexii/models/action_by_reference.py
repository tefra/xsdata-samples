from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.action import Action
from datexii.models.action_definition_versioned_reference import (
    ActionDefinitionVersionedReference,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class ActionByReference(Action):
    action_reference: ActionDefinitionVersionedReference = field(
        metadata={
            "name": "actionReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    action_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_actionByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
