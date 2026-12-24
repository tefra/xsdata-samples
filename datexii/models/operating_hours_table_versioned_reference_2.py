from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class OperatingHoursTableVersionedReference2(VersionedReference):
    class Meta:
        name = "_OperatingHoursTableVersionedReference"

    target_class: str = field(
        init=False,
        default="afac:OperatingHoursTable",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
