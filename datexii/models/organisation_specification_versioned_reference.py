from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OrganisationSpecificationVersionedReference(VersionedReference):
    class Meta:
        name = "_OrganisationSpecificationVersionedReference"

    target_class: str = field(
        init=False,
        default="fac:OrganisationSpecification",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
