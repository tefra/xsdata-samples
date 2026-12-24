from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class PredefinedConditionVersionedReference1(VersionedReference):
    class Meta:
        name = "_PredefinedConditionVersionedReference"

    target_class: str = field(
        init=False,
        default="tro:PredefinedCondition",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
