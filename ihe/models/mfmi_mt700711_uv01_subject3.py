from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.mfmi_mt700711_uv01_prior_registered_role import (
    MfmiMt700711Uv01PriorRegisteredRole,
)
from ihe.models.null_flavor import NullFlavor
from ihe.models.participation_target_subject import ParticipationTargetSubject

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class MfmiMt700711Uv01Subject3:
    class Meta:
        name = "MFMI_MT700711UV01.Subject3"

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
    prior_registered_role: MfmiMt700711Uv01PriorRegisteredRole | None = field(
        metadata={
            "name": "priorRegisteredRole",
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
    type_code: ParticipationTargetSubject = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
