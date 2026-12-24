from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.organisation_1 import Organisation1
from datexii.models.organisation_specification_versioned_reference import (
    OrganisationSpecificationVersionedReference,
)
from datexii.models.organisation_table_versioned_reference_1 import (
    OrganisationTableVersionedReference1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OrganisationByReference1(Organisation1):
    class Meta:
        name = "OrganisationByReference"

    organisation_reference: OrganisationSpecificationVersionedReference = (
        field(
            metadata={
                "name": "organisationReference",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/facilities",
            }
        )
    )
    organisation_table_reference: (
        OrganisationTableVersionedReference1 | None
    ) = field(
        default=None,
        metadata={
            "name": "organisationTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    organisation_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_organisationByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
