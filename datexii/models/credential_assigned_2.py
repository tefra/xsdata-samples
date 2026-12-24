from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.credential_2 import Credential2
from datexii.models.extension_type import ExtensionType
from datexii.models.organisation_versioned_reference_2 import (
    OrganisationVersionedReference2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class CredentialAssigned2(Credential2):
    class Meta:
        name = "CredentialAssigned"

    local_identifier: str | None = field(
        default=None,
        metadata={
            "name": "localIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    issuer: OrganisationVersionedReference2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    credential_assigned_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_credentialAssignedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
