from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.strategy import Strategy
from datexii.models.strategy_definition_versioned_reference import (
    StrategyDefinitionVersionedReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class StrategyByReference(Strategy):
    strategy_reference: StrategyDefinitionVersionedReference = field(
        metadata={
            "name": "strategyReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    strategy_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_strategyByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
