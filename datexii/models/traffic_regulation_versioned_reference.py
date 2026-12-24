from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class TrafficRegulationVersionedReference(VersionedReference):
    class Meta:
        name = "_TrafficRegulationVersionedReference"

    target_class: str = field(
        init=False,
        default="tro:TrafficRegulation",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
