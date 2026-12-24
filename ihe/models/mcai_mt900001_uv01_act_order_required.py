from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_class_root import ActClassRoot
from ihe.models.act_mood import ActMood
from ihe.models.cd import Ce
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.mcai_mt900001_uv01_subject import McaiMt900001Uv01Subject
from ihe.models.null_flavor import NullFlavor
from ihe.models.sxcm_ts import SxcmTs

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class McaiMt900001Uv01ActOrderRequired:
    class Meta:
        name = "MCAI_MT900001UV01.ActOrderRequired"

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
    code: Ce | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    effective_time: list[SxcmTs] = field(
        default_factory=list,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    subject: list[McaiMt900001Uv01Subject | None] = field(
        default_factory=list,
        metadata={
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
    mood_code: ActMood = field(
        init=False,
        default=ActMood.RQO,
        metadata={
            "name": "moodCode",
            "type": "Attribute",
            "required": True,
        },
    )
