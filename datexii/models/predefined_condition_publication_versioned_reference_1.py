from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class PredefinedConditionPublicationVersionedReference1(VersionedReference):
    class Meta:
        name = "_PredefinedConditionPublicationVersionedReference"

    target_class: str = field(
        init=False,
        default="tro:PredefinedConditionPublication",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
