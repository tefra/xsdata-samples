from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.action_definition_versioned_reference import (
    ActionDefinitionVersionedReference,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.measure_definition_versioned_reference import (
    MeasureDefinitionVersionedReference,
)
from datexii.models.strategy_definition_versioned_reference import (
    StrategyDefinitionVersionedReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class TmplanImplementingAction:
    non_predefined_action_id_reference: str | None = field(
        default=None,
        metadata={
            "name": "nonPredefinedActionIdReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        },
    )
    predefined_action_reference: ActionDefinitionVersionedReference | None = (
        field(
            default=None,
            metadata={
                "name": "predefinedActionReference",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            },
        )
    )
    predefined_measure_reference: (
        MeasureDefinitionVersionedReference | None
    ) = field(
        default=None,
        metadata={
            "name": "predefinedMeasureReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    predefined_strategy_reference: (
        StrategyDefinitionVersionedReference | None
    ) = field(
        default=None,
        metadata={
            "name": "predefinedStrategyReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    tmplan_implementing_action_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tmplanImplementingActionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
