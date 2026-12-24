from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class StrategyVersionedReference(VersionedReference):
    class Meta:
        name = "_StrategyVersionedReference"

    target_class: str = field(
        init=False,
        default="tmp:Strategy",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
