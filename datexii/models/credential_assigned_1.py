from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.credential_1 import Credential1
from datexii.models.extension_type import ExtensionType
from datexii.models.organisation_versioned_reference_1 import (
    OrganisationVersionedReference1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class CredentialAssigned1(Credential1):
    class Meta:
        name = "CredentialAssigned"

    local_identifier: str | None = field(
        default=None,
        metadata={
            "name": "localIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
        },
    )
    issuer: OrganisationVersionedReference1 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    credential_assigned_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_credentialAssignedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
