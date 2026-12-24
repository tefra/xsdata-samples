from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class StrategyDefinitionVersionedReference(VersionedReference):
    class Meta:
        name = "_StrategyDefinitionVersionedReference"

    target_class: str = field(
        init=False,
        default="tmp:StrategyDefinition",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
