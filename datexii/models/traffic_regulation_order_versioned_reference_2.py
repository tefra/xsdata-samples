from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class TrafficRegulationOrderVersionedReference2(VersionedReference):
    class Meta:
        name = "_TrafficRegulationOrderVersionedReference"

    target_class: str = field(
        init=False,
        default="tro:TrafficRegulationOrder",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
