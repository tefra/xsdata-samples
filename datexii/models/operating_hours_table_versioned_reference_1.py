from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OperatingHoursTableVersionedReference1(VersionedReference):
    class Meta:
        name = "_OperatingHoursTableVersionedReference"

    target_class: str = field(
        init=False,
        default="fac:OperatingHoursTable",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
