from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.location_reference import LocationReference

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class OperatorActionDefinition:
    target_location: list[LocationReference] = field(
        default_factory=list,
        metadata={
            "name": "targetLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    operator_action_definition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatorActionDefinitionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
