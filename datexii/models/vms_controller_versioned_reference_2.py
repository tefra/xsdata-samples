from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class VmsControllerVersionedReference2(VersionedReference):
    class Meta:
        name = "_VmsControllerVersionedReference"

    target_class: str = field(
        init=False,
        default="vms:VmsController",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
