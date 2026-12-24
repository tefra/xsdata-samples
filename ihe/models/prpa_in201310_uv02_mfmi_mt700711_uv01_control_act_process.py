from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_class_control_act import ActClassControlAct
from ihe.models.cd import (
    Cd,
    Ce,
)
from ihe.models.cs import Cs
from ihe.models.ed import Ed
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.mfmi_mt700711_uv01_author_or_performer import (
    MfmiMt700711Uv01AuthorOrPerformer,
)
from ihe.models.mfmi_mt700711_uv01_data_enterer import (
    MfmiMt700711Uv01DataEnterer,
)
from ihe.models.mfmi_mt700711_uv01_information_recipient import (
    MfmiMt700711Uv01InformationRecipient,
)
from ihe.models.mfmi_mt700711_uv01_overseer import MfmiMt700711Uv01Overseer
from ihe.models.mfmi_mt700711_uv01_query_ack import MfmiMt700711Uv01QueryAck
from ihe.models.mfmi_mt700711_uv01_reason import MfmiMt700711Uv01Reason
from ihe.models.null_flavor import NullFlavor
from ihe.models.prpa_in201310_uv02_mfmi_mt700711_uv01_subject1 import (
    PrpaIn201310Uv02MfmiMt700711Uv01Subject1,
)
from ihe.models.prpa_mt201307_uv02_query_by_parameter import (
    PrpaMt201307Uv02QueryByParameter,
)
from ihe.models.x_act_mood_intent_event import XActMoodIntentEvent

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaIn201310Uv02MfmiMt700711Uv01ControlActProcess:
    class Meta:
        name = "PRPA_IN201310UV02.MFMI_MT700711UV01.ControlActProcess"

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
    id: list[Ii] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    code: Cd | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    text: Ed | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    effective_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    priority_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "priorityCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    reason_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "reasonCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    language_code: Ce | None = field(
        default=None,
        metadata={
            "name": "languageCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    overseer: list[MfmiMt700711Uv01Overseer | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    author_or_performer: list[MfmiMt700711Uv01AuthorOrPerformer | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "authorOrPerformer",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            },
        )
    )
    data_enterer: list[MfmiMt700711Uv01DataEnterer | None] = field(
        default_factory=list,
        metadata={
            "name": "dataEnterer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    information_recipient: list[
        MfmiMt700711Uv01InformationRecipient | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "informationRecipient",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject: list[PrpaIn201310Uv02MfmiMt700711Uv01Subject1 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    reason_of: list[MfmiMt700711Uv01Reason | None] = field(
        default_factory=list,
        metadata={
            "name": "reasonOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    query_ack: MfmiMt700711Uv01QueryAck = field(
        metadata={
            "name": "queryAck",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    query_by_parameter: PrpaMt201307Uv02QueryByParameter | None = field(
        default=None,
        metadata={
            "name": "queryByParameter",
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
    class_code: ActClassControlAct = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    mood_code: XActMoodIntentEvent = field(
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        }
    )
