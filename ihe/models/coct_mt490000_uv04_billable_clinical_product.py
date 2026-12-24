from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_class_supply import ActClassSupply
from ihe.models.coct_mt490000_uv04_consultant import CoctMt490000Uv04Consultant
from ihe.models.coct_mt490000_uv04_destination import (
    CoctMt490000Uv04Destination,
)
from ihe.models.coct_mt490000_uv04_location import CoctMt490000Uv04Location
from ihe.models.coct_mt490000_uv04_origin import CoctMt490000Uv04Origin
from ihe.models.coct_mt490000_uv04_pertinent_information import (
    CoctMt490000Uv04PertinentInformation,
)
from ihe.models.coct_mt490000_uv04_product import CoctMt490000Uv04Product
from ihe.models.coct_mt490000_uv04_referrer import CoctMt490000Uv04Referrer
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.x_act_mood_intent_event import XActMoodIntentEvent

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt490000Uv04BillableClinicalProduct:
    class Meta:
        name = "COCT_MT490000UV04.BillableClinicalProduct"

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
    id: Ii | None = field(
        default=None,
        metadata={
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
    product: CoctMt490000Uv04Product | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    referrer: CoctMt490000Uv04Referrer | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    consultant: CoctMt490000Uv04Consultant | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    origin: CoctMt490000Uv04Origin | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    destination: CoctMt490000Uv04Destination | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    location: CoctMt490000Uv04Location | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    pertinent_information: list[
        CoctMt490000Uv04PertinentInformation | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "pertinentInformation",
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
    class_code: ActClassSupply = field(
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
