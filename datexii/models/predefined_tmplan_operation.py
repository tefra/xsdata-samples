from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.location_reference import LocationReference
from datexii.models.predefined_measure_selected import (
    PredefinedMeasureSelected,
)
from datexii.models.scenario_versioned_reference import (
    ScenarioVersionedReference,
)
from datexii.models.strategy_versioned_reference import (
    StrategyVersionedReference,
)
from datexii.models.tmplan_operation import TmplanOperation
from datexii.models.tmplan_table_versioned_reference import (
    TmplanTableVersionedReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class PredefinedTmplanOperation(TmplanOperation):
    tmplan_table_reference: TmplanTableVersionedReference = field(
        metadata={
            "name": "tmplanTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    predefined_scenario_reference: ScenarioVersionedReference | None = field(
        default=None,
        metadata={
            "name": "predefinedScenarioReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    predefined_strategy_reference: StrategyVersionedReference | None = field(
        default=None,
        metadata={
            "name": "predefinedStrategyReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    predefined_measure_selected: PredefinedMeasureSelected | None = field(
        default=None,
        metadata={
            "name": "predefinedMeasureSelected",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    problem_location_override: LocationReference | None = field(
        default=None,
        metadata={
            "name": "problemLocationOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    predefined_tmplan_operation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_predefinedTmplanOperationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
