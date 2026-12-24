from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.communication_function_type import CommunicationFunctionType
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.mcci_mt000200_uv01_entity_rsp import McciMt000200Uv01EntityRsp
from ihe.models.null_flavor import NullFlavor
from ihe.models.tel import Tel

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class McciMt000200Uv01RespondTo:
    class Meta:
        name = "MCCI_MT000200UV01.RespondTo"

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
    telecom: Tel | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    entity_rsp: list[McciMt000200Uv01EntityRsp | None] = field(
        default_factory=list,
        metadata={
            "name": "entityRsp",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
            "nillable": True,
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    type_code: CommunicationFunctionType = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
