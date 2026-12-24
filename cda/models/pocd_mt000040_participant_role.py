from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.ad import Ad
from cda.models.cd import Ce
from cda.models.cs import Cs
from cda.models.identified_by import IdentifiedBy
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_device import PocdMt000040Device
from cda.models.pocd_mt000040_entity import PocdMt000040Entity
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.pocd_mt000040_playing_entity import PocdMt000040PlayingEntity
from cda.models.role_class_root import RoleClassRoot
from cda.models.specialty import Specialty
from cda.models.tel import Tel

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040ParticipantRole:
    class Meta:
        name = "POCD_MT000040.ParticipantRole"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: PocdMt000040InfrastructureRootTypeId | None = field(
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
    identified_by: list[IdentifiedBy] = field(
        default_factory=list,
        metadata={
            "name": "identifiedBy",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    code: Ce | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    specialty: list[Specialty] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    addr: list[Ad] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    telecom: list[Tel] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    playing_device: PocdMt000040Device | None = field(
        default=None,
        metadata={
            "name": "playingDevice",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    playing_entity: PocdMt000040PlayingEntity | None = field(
        default=None,
        metadata={
            "name": "playingEntity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    scoping_entity: PocdMt000040Entity | None = field(
        default=None,
        metadata={
            "name": "scopingEntity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    class_code: RoleClassRoot = field(
        default=RoleClassRoot.ROL,
        metadata={
            "name": "classCode",
            "type": "Attribute",
        },
    )
