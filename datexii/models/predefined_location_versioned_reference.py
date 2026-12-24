from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PredefinedLocationVersionedReference(VersionedReference):
    class Meta:
        name = "_PredefinedLocationVersionedReference"

    target_class: str = field(
        init=False,
        default="loc:PredefinedLocation",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
