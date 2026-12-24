from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Ce
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.int_mod import Int
from ihe.models.mcci_mt000200_uv01_acknowledgement_detail import (
    McciMt000200Uv01AcknowledgementDetail,
)
from ihe.models.mcci_mt000200_uv01_target_message import (
    McciMt000200Uv01TargetMessage,
)
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class McciMt000200Uv01Acknowledgement:
    class Meta:
        name = "MCCI_MT000200UV01.Acknowledgement"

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
    type_code: Cs | None = field(
        metadata={
            "name": "typeCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    expected_sequence_number: Int | None = field(
        default=None,
        metadata={
            "name": "expectedSequenceNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    message_waiting_number: Int | None = field(
        default=None,
        metadata={
            "name": "messageWaitingNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    message_waiting_priority_code: Ce | None = field(
        default=None,
        metadata={
            "name": "messageWaitingPriorityCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    target_message: McciMt000200Uv01TargetMessage | None = field(
        metadata={
            "name": "targetMessage",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        }
    )
    acknowledgement_detail: list[
        McciMt000200Uv01AcknowledgementDetail | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "acknowledgementDetail",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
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
