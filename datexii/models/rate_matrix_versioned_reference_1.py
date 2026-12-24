from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RateMatrixVersionedReference1(VersionedReference):
    class Meta:
        name = "_RateMatrixVersionedReference"

    target_class: str = field(
        init=False,
        default="fac:RateMatrix",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
