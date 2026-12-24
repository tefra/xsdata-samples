from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.non_predefined_action import NonPredefinedAction
from datexii.models.tmplan_operation import TmplanOperation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class NonPredefinedTmplanOperation(TmplanOperation):
    non_predefined_scenario_description: MultilingualString = field(
        metadata={
            "name": "nonPredefinedScenarioDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    non_predefined_scenario_id: str | None = field(
        default=None,
        metadata={
            "name": "nonPredefinedScenarioId",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        },
    )
    non_predefined_strategy_description: MultilingualString = field(
        metadata={
            "name": "nonPredefinedStrategyDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    non_predefined_strategy_id: str | None = field(
        default=None,
        metadata={
            "name": "nonPredefinedStrategyId",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        },
    )
    non_predefined_action: list[NonPredefinedAction] = field(
        default_factory=list,
        metadata={
            "name": "nonPredefinedAction",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "min_occurs": 1,
        },
    )
    non_predefined_tmplan_operation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_nonPredefinedTmplanOperationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
