from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_class_procedure import ActClassProcedure
from ihe.models.cd import Ce
from ihe.models.coct_mt740000_uv04_location import CoctMt740000Uv04Location
from ihe.models.coct_mt740000_uv04_performer import CoctMt740000Uv04Performer
from ihe.models.coct_mt740000_uv04_pertinent_information1 import (
    CoctMt740000Uv04PertinentInformation1,
)
from ihe.models.coct_mt740000_uv04_pertinent_information2 import (
    CoctMt740000Uv04PertinentInformation2,
)
from ihe.models.coct_mt740000_uv04_reference import CoctMt740000Uv04Reference
from ihe.models.coct_mt740000_uv04_responsible_party import (
    CoctMt740000Uv04ResponsibleParty,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.x_act_mood_intent_event import XActMoodIntentEvent

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt740000Uv04OralHealthService:
    class Meta:
        name = "COCT_MT740000UV04.OralHealthService"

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
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    code: Cs | None = field(
        metadata={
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
    reason_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "reasonCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "max_occurs": 5,
        },
    )
    target_site_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "targetSiteCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    responsible_party: CoctMt740000Uv04ResponsibleParty | None = field(
        default=None,
        metadata={
            "name": "responsibleParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    performer: CoctMt740000Uv04Performer | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    location: list[CoctMt740000Uv04Location | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    pertinent_information1: list[
        CoctMt740000Uv04PertinentInformation1 | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "pertinentInformation1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    pertinent_information2: list[
        CoctMt740000Uv04PertinentInformation2 | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "pertinentInformation2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    referenced_by: CoctMt740000Uv04Reference | None = field(
        default=None,
        metadata={
            "name": "referencedBy",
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
    class_code: ActClassProcedure = field(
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
