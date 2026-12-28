from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.act_reference import ActReference
from cda.models.act_relationship_fulfills import ActRelationshipFulfills
from cda.models.cs import Cs
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class InFulfillmentOf11:
    class Meta:
        name = "InFulfillmentOf1"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    type_id: PocdMt000040InfrastructureRootTypeId | None = field(
        default=None,
        metadata={
            "name": "typeId",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    template_id: list[Ii] = field(
        default_factory=list,
        metadata={
            "name": "templateId",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    act_reference: ActReference = field(
        metadata={
            "name": "actReference",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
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
        init=False,
        default=ActRelationshipFulfills.FLFS,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
            "required": True,
        },
    )
    inversion_ind: str | None = field(
        default=None,
        metadata={
            "name": "inversionInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
    negation_ind: str | None = field(
        default=None,
        metadata={
            "name": "negationInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
