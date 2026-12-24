from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.ad import Ad
from cda.models.cd import Ce
from cda.models.cs import Cs
from cda.models.identified_by import IdentifiedBy
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_authoring_device import (
    PocdMt000040AuthoringDevice,
)
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.pocd_mt000040_organization import PocdMt000040Organization
from cda.models.pocd_mt000040_person import PocdMt000040Person
from cda.models.role_class_assigned_entity import RoleClassAssignedEntity
from cda.models.specialty import Specialty
from cda.models.tel import Tel

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040AssignedAuthor:
    class Meta:
        name = "POCD_MT000040.AssignedAuthor"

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
            "min_occurs": 1,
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
    assigned_person: PocdMt000040Person | None = field(
        default=None,
        metadata={
            "name": "assignedPerson",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    assigned_authoring_device: PocdMt000040AuthoringDevice | None = field(
        default=None,
        metadata={
            "name": "assignedAuthoringDevice",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    represented_organization: PocdMt000040Organization | None = field(
        default=None,
        metadata={
            "name": "representedOrganization",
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
    class_code: RoleClassAssignedEntity = field(
        init=False,
        default=RoleClassAssignedEntity.ASSIGNED,
        metadata={
            "name": "classCode",
            "type": "Attribute",
        },
    )
