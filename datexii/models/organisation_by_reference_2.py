from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.organisation_2 import Organisation2
from datexii.models.organisation_table_versioned_reference_2 import (
    OrganisationTableVersionedReference2,
)
from datexii.models.referenceable_organisation_versioned_reference import (
    ReferenceableOrganisationVersionedReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class OrganisationByReference2(Organisation2):
    class Meta:
        name = "OrganisationByReference"

    organisation_reference: ReferenceableOrganisationVersionedReference = (
        field(
            metadata={
                "name": "organisationReference",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/afirFacilities",
            }
        )
    )
    organisation_table_reference: (
        OrganisationTableVersionedReference2 | None
    ) = field(
        default=None,
        metadata={
            "name": "organisationTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    organisation_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_organisationByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
