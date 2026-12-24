from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_class import ActClass
from ihe.models.act_mood import ActMood
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.mfmi_mt700701_uv01_author2 import MfmiMt700701Uv01Author2
from ihe.models.mfmi_mt700701_uv01_custodian import MfmiMt700701Uv01Custodian
from ihe.models.mfmi_mt700701_uv01_definition import MfmiMt700701Uv01Definition
from ihe.models.mfmi_mt700701_uv01_in_fulfillment_of import (
    MfmiMt700701Uv01InFulfillmentOf,
)
from ihe.models.mfmi_mt700701_uv01_replacement_of import (
    MfmiMt700701Uv01ReplacementOf,
)
from ihe.models.null_flavor import NullFlavor
from ihe.models.prpa_in201302_uv02_mfmi_mt700701_uv01_subject2 import (
    PrpaIn201302Uv02MfmiMt700701Uv01Subject2,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaIn201302Uv02MfmiMt700701Uv01RegistrationEvent:
    class Meta:
        name = "PRPA_IN201302UV02.MFMI_MT700701UV01.RegistrationEvent"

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
    status_code: Cs | None = field(
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    effective_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    subject1: PrpaIn201302Uv02MfmiMt700701Uv01Subject2 | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    author: MfmiMt700701Uv01Author2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    custodian: MfmiMt700701Uv01Custodian | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        }
    )
    in_fulfillment_of: list[MfmiMt700701Uv01InFulfillmentOf | None] = field(
        default_factory=list,
        metadata={
            "name": "inFulfillmentOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    definition: list[MfmiMt700701Uv01Definition | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    replacement_of: list[MfmiMt700701Uv01ReplacementOf | None] = field(
        default_factory=list,
        metadata={
            "name": "replacementOf",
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
    class_code: ActClass = field(
        init=False,
        default=ActClass.REG,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
        },
    )
    mood_code: ActMood = field(
        init=False,
        default=ActMood.EVN,
        metadata={
            "name": "moodCode",
            "type": "Attribute",
            "required": True,
        },
    )
