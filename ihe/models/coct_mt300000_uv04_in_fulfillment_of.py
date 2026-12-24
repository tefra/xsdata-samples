from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_relationship_fulfills import ActRelationshipFulfills
from ihe.models.coct_mt300000_uv04_substance_administration_order import (
    CoctMt300000Uv04SubstanceAdministrationOrder,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt300000Uv04InFulfillmentOf:
    class Meta:
        name = "COCT_MT300000UV04.InFulfillmentOf"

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
    substance_administration_order: (
        CoctMt300000Uv04SubstanceAdministrationOrder | None
    ) = field(
        metadata={
            "name": "substanceAdministrationOrder",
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
