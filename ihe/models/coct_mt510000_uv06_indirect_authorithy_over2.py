from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt510000_uv06_policy_holder import (
    CoctMt510000Uv06PolicyHolder,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_link_type import RoleLinkType

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt510000Uv06IndirectAuthorithyOver2:
    class Meta:
        name = "COCT_MT510000UV06.IndirectAuthorithyOver2"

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
    policy_holder: CoctMt510000Uv06PolicyHolder | None = field(
        metadata={
            "name": "policyHolder",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        }
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    type_code: RoleLinkType = field(
        init=False,
        default=RoleLinkType.INDAUTH,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
            "required": True,
        },
    )
