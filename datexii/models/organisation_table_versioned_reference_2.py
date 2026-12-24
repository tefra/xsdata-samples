from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class OrganisationTableVersionedReference2(VersionedReference):
    class Meta:
        name = "_OrganisationTableVersionedReference"

    target_class: str = field(
        init=False,
        default="afac:OrganisationTable",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
