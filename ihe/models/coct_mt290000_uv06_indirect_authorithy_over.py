from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt290000_uv06_health_care_provider import (
    CoctMt290000Uv06HealthCareProvider,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_link_type import RoleLinkType

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt290000Uv06IndirectAuthorithyOver:
    class Meta:
        name = "COCT_MT290000UV06.IndirectAuthorithyOver"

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
    health_care_provider: CoctMt290000Uv06HealthCareProvider | None = field(
        metadata={
            "name": "healthCareProvider",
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
