from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_relationship_fulfills import ActRelationshipFulfills
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.mfmi_mt700701_uv01_registration_request import (
    MfmiMt700701Uv01RegistrationRequest,
)
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class MfmiMt700701Uv01InFulfillmentOf:
    class Meta:
        name = "MFMI_MT700701UV01.InFulfillmentOf"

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
    registration_request: MfmiMt700701Uv01RegistrationRequest | None = field(
        metadata={
            "name": "registrationRequest",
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
    type_code: ActRelationshipFulfills = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
