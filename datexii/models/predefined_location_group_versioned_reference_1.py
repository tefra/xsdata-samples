from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PredefinedLocationGroupVersionedReference1(VersionedReference):
    class Meta:
        name = "_PredefinedLocationGroupVersionedReference"

    target_class: str = field(
        init=False,
        default="loc:PredefinedLocationGroup",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
