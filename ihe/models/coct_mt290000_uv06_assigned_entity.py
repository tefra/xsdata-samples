from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Ce
from ihe.models.coct_mt290000_uv06_device2 import CoctMt290000Uv06Device2
from ihe.models.coct_mt290000_uv06_indirect_authorithy_over import (
    CoctMt290000Uv06IndirectAuthorithyOver,
)
from ihe.models.coct_mt290000_uv06_non_person_living_subject import (
    CoctMt290000Uv06NonPersonLivingSubject,
)
from ihe.models.coct_mt290000_uv06_provider_person import (
    CoctMt290000Uv06ProviderPerson,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_assigned_entity import RoleClassAssignedEntity

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt290000Uv06AssignedEntity:
    class Meta:
        name = "COCT_MT290000UV06.AssignedEntity"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: Ii | None = field(
        default=None,
        metadata={
            "name": "typeId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    template_id: list[Ii] = field(
        default_factory=list,
        metadata={
            "name": "templateId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    id: list[Ii] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    code: Ce | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    assigned_provider_person_or_assigned_non_person_living_subject_or_assigned_device: (
        CoctMt290000Uv06ProviderPerson
        | CoctMt290000Uv06NonPersonLivingSubject
        | CoctMt290000Uv06Device2
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "assignedProviderPerson",
                    "type": CoctMt290000Uv06ProviderPerson,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "assignedNonPersonLivingSubject",
                    "type": CoctMt290000Uv06NonPersonLivingSubject,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "assignedDevice",
                    "type": CoctMt290000Uv06Device2,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
        },
    )
    indirect_authority: list[CoctMt290000Uv06IndirectAuthorithyOver | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "indirectAuthority",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            },
        )
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    class_code: RoleClassAssignedEntity = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
