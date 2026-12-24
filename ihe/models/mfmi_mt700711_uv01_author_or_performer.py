from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Ce
from ihe.models.coct_mt090100_uv01_assigned_person import (
    CoctMt090100Uv01AssignedPerson,
)
from ihe.models.coct_mt090300_uv01_assigned_device import (
    CoctMt090300Uv01AssignedDevice,
)
from ihe.models.context_control import ContextControl
from ihe.models.cs import Cs
from ihe.models.ed import Ed
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.x_participation_author_performer import (
    XParticipationAuthorPerformer,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class MfmiMt700711Uv01AuthorOrPerformer:
    class Meta:
        name = "MFMI_MT700711UV01.AuthorOrPerformer"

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
    note_text: Ed | None = field(
        default=None,
        metadata={
            "name": "noteText",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    time: IvlTs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    mode_code: Ce | None = field(
        default=None,
        metadata={
            "name": "modeCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    signature_code: Ce | None = field(
        default=None,
        metadata={
            "name": "signatureCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    signature_text: Ed | None = field(
        default=None,
        metadata={
            "name": "signatureText",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    assigned_device_or_assigned_person: (
        CoctMt090300Uv01AssignedDevice | CoctMt090100Uv01AssignedPerson | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "assignedDevice",
                    "type": CoctMt090300Uv01AssignedDevice,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "assignedPerson",
                    "type": CoctMt090100Uv01AssignedPerson,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    type_code: XParticipationAuthorPerformer = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
    context_control_code: ContextControl = field(
        default=ContextControl.AP,
        metadata={
            "name": "contextControlCode",
            "type": "Attribute",
        },
    )
