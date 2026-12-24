from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activation_conditions import ActivationConditions
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.response_type import ResponseType
from datexii.models.strategy import Strategy
from datexii.models.strategy_measure import StrategyMeasure

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class StrategyDefinition(Strategy):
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
    short_name: str | None = field(
        default=None,
        metadata={
            "name": "shortName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        },
    )
    priority: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    strategy_measure: list[StrategyMeasure] = field(
        default_factory=list,
        metadata={
            "name": "strategyMeasure",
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
    overall_activation: ActivationConditions | None = field(
        default=None,
        metadata={
            "name": "overallActivation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    strategy_definition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_strategyDefinitionExtension",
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
