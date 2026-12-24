from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class MeasurementSiteTableVersionedReference1(VersionedReference):
    class Meta:
        name = "_MeasurementSiteTableVersionedReference"

    target_class: str = field(
        init=False,
        default="roa:MeasurementSiteTable",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
