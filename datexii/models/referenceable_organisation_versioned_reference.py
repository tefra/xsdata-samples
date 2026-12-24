from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class ReferenceableOrganisationVersionedReference(VersionedReference):
    class Meta:
        name = "_ReferenceableOrganisationVersionedReference"

    target_class: str = field(
        init=False,
        default="afac:ReferenceableOrganisation",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
