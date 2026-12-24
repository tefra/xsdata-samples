from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.action import Action
from datexii.models.activation_conditions import ActivationConditions
from datexii.models.extension_type import ExtensionType
from datexii.models.measure import Measure
from datexii.models.multilingual_string import MultilingualString
from datexii.models.organisation_reference import OrganisationReference
from datexii.models.response_type import ResponseType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class MeasureDefinition(Measure):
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
    responsible_road_operator: OrganisationReference = field(
        metadata={
            "name": "responsibleRoadOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    short_name: str | None = field(
        default=None,
        metadata={
            "name": "shortName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        },
    )
    action: list[Action] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "min_occurs": 1,
        },
    )
    response_type: ResponseType | None = field(
        default=None,
        metadata={
            "name": "responseType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    activation_conditions: ActivationConditions | None = field(
        default=None,
        metadata={
            "name": "activationConditions",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    measure_definition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_measureDefinitionExtension",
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
