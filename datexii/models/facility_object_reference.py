from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.reference import Reference

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class FacilityObjectReference(Reference):
    class Meta:
        name = "_FacilityObjectReference"

    target_class: str = field(
        init=False,
        default="fac:FacilityObject",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
