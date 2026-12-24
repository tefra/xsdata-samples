from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_relationship_fulfills import ActRelationshipFulfills
from ihe.models.coct_mt600000_uv06_prescription_order import (
    CoctMt600000Uv06PrescriptionOrder,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt600000Uv06InFulfillmentOf:
    class Meta:
        name = "COCT_MT600000UV06.InFulfillmentOf"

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
    prescription_order: CoctMt600000Uv06PrescriptionOrder = field(
        metadata={
            "name": "prescriptionOrder",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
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
