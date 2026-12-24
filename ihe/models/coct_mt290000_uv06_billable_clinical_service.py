from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_class_root import ActClassRoot
from ihe.models.act_mood_completion_track import ActMoodCompletionTrack
from ihe.models.cd import (
    Cd,
    Ce,
)
from ihe.models.coct_mt290000_uv06_author import CoctMt290000Uv06Author
from ihe.models.coct_mt290000_uv06_component1 import CoctMt290000Uv06Component1
from ihe.models.coct_mt290000_uv06_component2 import CoctMt290000Uv06Component2
from ihe.models.coct_mt290000_uv06_consultant import CoctMt290000Uv06Consultant
from ihe.models.coct_mt290000_uv06_in_fulfillment_of import (
    CoctMt290000Uv06InFulfillmentOf,
)
from ihe.models.coct_mt290000_uv06_location import CoctMt290000Uv06Location
from ihe.models.coct_mt290000_uv06_performer import CoctMt290000Uv06Performer
from ihe.models.coct_mt290000_uv06_product1 import CoctMt290000Uv06Product1
from ihe.models.coct_mt290000_uv06_reason1 import CoctMt290000Uv06Reason1
from ihe.models.coct_mt290000_uv06_reason3 import CoctMt290000Uv06Reason3
from ihe.models.coct_mt290000_uv06_reason4 import CoctMt290000Uv06Reason4
from ihe.models.coct_mt290000_uv06_responsible_party import (
    CoctMt290000Uv06ResponsibleParty,
)
from ihe.models.coct_mt290000_uv06_reusable_device import (
    CoctMt290000Uv06ReusableDevice,
)
from ihe.models.coct_mt290000_uv06_secondary_performer import (
    CoctMt290000Uv06SecondaryPerformer,
)
from ihe.models.coct_mt290000_uv06_subject import CoctMt290000Uv06Subject
from ihe.models.coct_mt290000_uv06_subject2 import CoctMt290000Uv06Subject2
from ihe.models.coct_mt290000_uv06_subject5 import CoctMt290000Uv06Subject5
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_int import IvlInt
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt290000Uv06BillableClinicalService:
    class Meta:
        name = "COCT_MT290000UV06.BillableClinicalService"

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
    priority_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "priorityCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    confidentiality_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "confidentialityCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    repeat_number: IvlInt | None = field(
        default=None,
        metadata={
            "name": "repeatNumber",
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
    subject: list[CoctMt290000Uv06Subject5 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    reusable_device: CoctMt290000Uv06ReusableDevice | None = field(
        default=None,
        metadata={
            "name": "reusableDevice",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    product: list[CoctMt290000Uv06Product1 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    responsible_party: CoctMt290000Uv06ResponsibleParty | None = field(
        default=None,
        metadata={
            "name": "responsibleParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    secondary_performer: list[CoctMt290000Uv06SecondaryPerformer | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "secondaryPerformer",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            },
        )
    )
    performer: CoctMt290000Uv06Performer | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    author: CoctMt290000Uv06Author | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    consultant: list[CoctMt290000Uv06Consultant | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    location: CoctMt290000Uv06Location | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    in_fulfillment_of: list[CoctMt290000Uv06InFulfillmentOf | None] = field(
        default_factory=list,
        metadata={
            "name": "inFulfillmentOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    reason1: list[CoctMt290000Uv06Reason1 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    reason2: list[CoctMt290000Uv06Reason4 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    reason3: list[CoctMt290000Uv06Reason3 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    component: CoctMt290000Uv06Component2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of1: list[CoctMt290000Uv06Subject2 | None] = field(
        default_factory=list,
        metadata={
            "name": "subjectOf1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of2: CoctMt290000Uv06Subject | None = field(
        default=None,
        metadata={
            "name": "subjectOf2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    component_of: list[CoctMt290000Uv06Component1 | None] = field(
        default_factory=list,
        metadata={
            "name": "componentOf",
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
    class_code: ActClassRoot = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    mood_code: ActMoodCompletionTrack = field(
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        }
    )
