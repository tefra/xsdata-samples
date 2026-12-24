from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activation_conditions import ActivationConditions
from datexii.models.extension_type import ExtensionType
from datexii.models.measure import Measure

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class StrategyMeasure:
    processing_index: int | None = field(
        default=None,
        metadata={
            "name": "processingIndex",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    essential_for_strategy: bool | None = field(
        default=None,
        metadata={
            "name": "essentialForStrategy",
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
    measure: Measure = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    strategy_measure_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_strategyMeasureExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
