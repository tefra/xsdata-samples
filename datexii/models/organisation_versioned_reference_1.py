from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OrganisationVersionedReference1(VersionedReference):
    class Meta:
        name = "_OrganisationVersionedReference"

    target_class: str = field(
        init=False,
        default="fac:Organisation",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
