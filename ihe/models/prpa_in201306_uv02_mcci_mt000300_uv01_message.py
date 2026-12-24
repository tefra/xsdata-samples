from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cs import Cs
from ihe.models.ed import Ed
from ihe.models.ii import Ii
from ihe.models.mcci_mt000300_uv01_acknowledgement import (
    McciMt000300Uv01Acknowledgement,
)
from ihe.models.mcci_mt000300_uv01_attention_line import (
    McciMt000300Uv01AttentionLine,
)
from ihe.models.mcci_mt000300_uv01_receiver import McciMt000300Uv01Receiver
from ihe.models.mcci_mt000300_uv01_respond_to import McciMt000300Uv01RespondTo
from ihe.models.mcci_mt000300_uv01_sender import McciMt000300Uv01Sender
from ihe.models.null_flavor import NullFlavor
from ihe.models.prpa_in201306_uv02_mfmi_mt700711_uv01_control_act_process import (
    PrpaIn201306Uv02MfmiMt700711Uv01ControlActProcess,
)
from ihe.models.st import St
from ihe.models.ts import Ts

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaIn201306Uv02McciMt000300Uv01Message:
    class Meta:
        name = "PRPA_IN201306UV02.MCCI_MT000300UV01.Message"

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
    id: Ii = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    creation_time: Ts = field(
        metadata={
            "name": "creationTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    security_text: St | None = field(
        default=None,
        metadata={
            "name": "securityText",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    version_code: Cs | None = field(
        default=None,
        metadata={
            "name": "versionCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    interaction_id: Ii = field(
        metadata={
            "name": "interactionId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    profile_id: list[Ii] = field(
        default_factory=list,
        metadata={
            "name": "profileId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    processing_code: Cs = field(
        metadata={
            "name": "processingCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    processing_mode_code: Cs = field(
        metadata={
            "name": "processingModeCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    accept_ack_code: Cs = field(
        metadata={
            "name": "acceptAckCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    attachment_text: list[Ed] = field(
        default_factory=list,
        metadata={
            "name": "attachmentText",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    receiver: list[McciMt000300Uv01Receiver] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
    respond_to: list[McciMt000300Uv01RespondTo | None] = field(
        default_factory=list,
        metadata={
            "name": "respondTo",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    sender: McciMt000300Uv01Sender = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    attention_line: list[McciMt000300Uv01AttentionLine | None] = field(
        default_factory=list,
        metadata={
            "name": "attentionLine",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    acknowledgement: list[McciMt000300Uv01Acknowledgement | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    control_act_process: PrpaIn201306Uv02MfmiMt700711Uv01ControlActProcess = (
        field(
            metadata={
                "name": "controlActProcess",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
            }
        )
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
