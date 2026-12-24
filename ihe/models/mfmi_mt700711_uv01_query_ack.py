from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.int_mod import Int
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class MfmiMt700711Uv01QueryAck:
    class Meta:
        name = "MFMI_MT700711UV01.QueryAck"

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
    query_id: Ii | None = field(
        default=None,
        metadata={
            "name": "queryId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    status_code: Cs | None = field(
        default=None,
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    query_response_code: Cs = field(
        metadata={
            "name": "queryResponseCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    result_total_quantity: Int | None = field(
        default=None,
        metadata={
            "name": "resultTotalQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    result_current_quantity: Int | None = field(
        default=None,
        metadata={
            "name": "resultCurrentQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    result_remaining_quantity: Int | None = field(
        default=None,
        metadata={
            "name": "resultRemainingQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
