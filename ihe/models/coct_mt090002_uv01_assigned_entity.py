from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ad import Ad
from ihe.models.cd import Ce
from ihe.models.coct_mt090002_uv01_device import CoctMt090002Uv01Device
from ihe.models.coct_mt090002_uv01_organization import (
    CoctMt090002Uv01Organization,
)
from ihe.models.coct_mt090002_uv01_person import CoctMt090002Uv01Person
from ihe.models.coct_mt150002_uv01_organization import (
    CoctMt150002Uv01Organization,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_assigned_entity import RoleClassAssignedEntity

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt090002Uv01AssignedEntity:
    class Meta:
        name = "COCT_MT090002UV01.AssignedEntity"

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
            "min_occurs": 1,
        },
    )
    code: Ce | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    addr: list[Ad] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    assigned_person_or_assigned_device_or_assigned_organization: (
        CoctMt090002Uv01Person
        | CoctMt090002Uv01Device
        | CoctMt090002Uv01Organization
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "assignedPerson",
                    "type": CoctMt090002Uv01Person,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "assignedDevice",
                    "type": CoctMt090002Uv01Device,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "assignedOrganization",
                    "type": CoctMt090002Uv01Organization,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
        },
    )
    represented_organization: CoctMt150002Uv01Organization | None = field(
        metadata={
            "name": "representedOrganization",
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
    class_code: RoleClassAssignedEntity = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
