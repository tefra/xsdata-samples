from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.action import Action
from datexii.models.activation_delay import ActivationDelay
from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operator_action_definition import OperatorActionDefinition

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class ActionDefinition(Action):
    external_identification: str | None = field(
        default=None,
        metadata={
            "name": "externalIdentification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        },
    )
    description: MultilingualString = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    action_implementer: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "actionImplementer",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    operator_action_definition: OperatorActionDefinition | None = field(
        default=None,
        metadata={
            "name": "operatorActionDefinition",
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
    action_definition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_actionDefinitionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
