from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_class import ActClass
from ihe.models.act_mood_intent import ActMoodIntent
from ihe.models.coct_mt600000_uv06_in_fulfillment_of import (
    CoctMt600000Uv06InFulfillmentOf,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt600000Uv06PrescriptionIntent:
    class Meta:
        name = "COCT_MT600000UV06.PrescriptionIntent"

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
    in_fulfillment_of: CoctMt600000Uv06InFulfillmentOf | None = field(
        metadata={
            "name": "inFulfillmentOf",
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
    class_code: ActClass = field(
        init=False,
        default=ActClass.SBADM,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
        },
    )
    mood_code: ActMoodIntent = field(
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        }
    )
