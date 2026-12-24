from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_class import ActClass
from ihe.models.coct_mt310000_uv04_in_fulfillment_of import (
    CoctMt310000Uv04InFulfillmentOf,
)
from ihe.models.coct_mt310000_uv04_location import CoctMt310000Uv04Location
from ihe.models.coct_mt310000_uv04_pertinent_information1 import (
    CoctMt310000Uv04PertinentInformation1,
)
from ihe.models.coct_mt310000_uv04_pertinent_information2 import (
    CoctMt310000Uv04PertinentInformation2,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.x_act_mood_intent_event import XActMoodIntentEvent

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt310000Uv04AccomodationSupplied:
    class Meta:
        name = "COCT_MT310000UV04.AccomodationSupplied"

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
    code: Cs | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    effective_time: IvlTs | None = field(
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    reason_code: Cs | None = field(
        metadata={
            "name": "reasonCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    location: CoctMt310000Uv04Location | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    in_fulfillment_of: CoctMt310000Uv04InFulfillmentOf | None = field(
        metadata={
            "name": "inFulfillmentOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    pertinent_information1: CoctMt310000Uv04PertinentInformation1 | None = (
        field(
            default=None,
            metadata={
                "name": "pertinentInformation1",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            },
        )
    )
    pertinent_information2: CoctMt310000Uv04PertinentInformation2 | None = (
        field(
            metadata={
                "name": "pertinentInformation2",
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
    class_code: ActClass = field(
        init=False,
        default=ActClass.ACCM,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
        },
    )
    mood_code: XActMoodIntentEvent = field(
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        }
    )
