from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RateMatrixVersionedReference2(VersionedReference):
    class Meta:
        name = "_RateMatrixVersionedReference"

    target_class: str = field(
        init=False,
        default="afac:RateMatrix",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
