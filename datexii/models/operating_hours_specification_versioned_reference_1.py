from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OperatingHoursSpecificationVersionedReference1(VersionedReference):
    class Meta:
        name = "_OperatingHoursSpecificationVersionedReference"

    target_class: str = field(
        init=False,
        default="fac:OperatingHoursSpecification",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
