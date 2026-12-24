from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class ActionDefinitionVersionedReference(VersionedReference):
    class Meta:
        name = "_ActionDefinitionVersionedReference"

    target_class: str = field(
        init=False,
        default="tmp:ActionDefinition",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
