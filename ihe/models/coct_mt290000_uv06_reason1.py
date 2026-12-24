from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_relationship_reason import ActRelationshipReason
from ihe.models.coct_mt290000_uv06_injury import CoctMt290000Uv06Injury
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.int_mod import Int
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt290000Uv06Reason1:
    class Meta:
        name = "COCT_MT290000UV06.Reason1"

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
    sequence_number: Int | None = field(
        metadata={
            "name": "sequenceNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    injury: CoctMt290000Uv06Injury | None = field(
        metadata={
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
    type_code: ActRelationshipReason = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
