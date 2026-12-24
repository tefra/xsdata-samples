from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.reference import Reference

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class OrganisationReference(Reference):
    class Meta:
        name = "_OrganisationReference"

    target_class: str = field(
        init=False,
        default="fac:Organisation",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
