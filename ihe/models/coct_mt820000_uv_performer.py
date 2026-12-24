from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Cv
from ihe.models.coct_mt820000_uv_assigned_provider import (
    CoctMt820000UvAssignedProvider,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.participation_physical_performer import (
    ParticipationPhysicalPerformer,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt820000UvPerformer:
    class Meta:
        name = "COCT_MT820000UV.Performer"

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
    function_code: Cv | None = field(
        default=None,
        metadata={
            "name": "functionCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    assigned_provider: CoctMt820000UvAssignedProvider | None = field(
        metadata={
            "name": "assignedProvider",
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
    type_code: ParticipationPhysicalPerformer = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
