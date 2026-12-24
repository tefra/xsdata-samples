from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class SituationRecordVersionedReference2(VersionedReference):
    class Meta:
        name = "_SituationRecordVersionedReference"

    target_class: str = field(
        init=False,
        default="sit:SituationRecord",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
