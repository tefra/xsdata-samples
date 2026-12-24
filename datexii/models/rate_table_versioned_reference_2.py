from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RateTableVersionedReference2(VersionedReference):
    class Meta:
        name = "_RateTableVersionedReference"

    target_class: str = field(
        init=False,
        default="afac:RateTable",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
