from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Ce
from ihe.models.coct_mt050000_uv01_patient import CoctMt050000Uv01Patient
from ihe.models.coct_mt090000_uv01_assigned_entity import (
    CoctMt090000Uv01AssignedEntity,
)
from ihe.models.coct_mt530000_uv_related_entity import (
    CoctMt530000UvRelatedEntity,
)
from ihe.models.context_control import ContextControl
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.participation_type import ParticipationType

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt530000UvInformant:
    class Meta:
        name = "COCT_MT530000UV.Informant"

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
    function_code: Ce | None = field(
        default=None,
        metadata={
            "name": "functionCode",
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
    related_entity_or_patient_or_assigned_entity: (
        CoctMt530000UvRelatedEntity
        | CoctMt050000Uv01Patient
        | CoctMt090000Uv01AssignedEntity
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "relatedEntity",
                    "type": CoctMt530000UvRelatedEntity,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "patient",
                    "type": CoctMt050000Uv01Patient,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "assignedEntity",
                    "type": CoctMt090000Uv01AssignedEntity,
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
    type_code: ParticipationType = field(
        init=False,
        default=ParticipationType.INF,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
            "required": True,
        },
    )
    context_control_code: ContextControl = field(
        default=ContextControl.OP,
        metadata={
            "name": "contextControlCode",
            "type": "Attribute",
        },
    )
