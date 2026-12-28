from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_relationship_reason import ActRelationshipReason
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.mcai_mt900001_uv01_detected_issue_event import (
    McaiMt900001Uv01DetectedIssueEvent,
)
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class QuqiMt021001Uv01Reason:
    class Meta:
        name = "QUQI_MT021001UV01.Reason"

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
    detected_issue_event: McaiMt900001Uv01DetectedIssueEvent | None = field(
        metadata={
            "name": "detectedIssueEvent",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        }
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    type_code: ActRelationshipReason = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
    context_conduction_ind: str | None = field(
        default=None,
        metadata={
            "name": "contextConductionInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
