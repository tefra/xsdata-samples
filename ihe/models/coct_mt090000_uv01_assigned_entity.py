from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ad import Ad
from ihe.models.cd import Ce
from ihe.models.coct_mt090000_uv01_device import CoctMt090000Uv01Device
from ihe.models.coct_mt090000_uv01_organization import (
    CoctMt090000Uv01Organization,
)
from ihe.models.coct_mt090000_uv01_person import CoctMt090000Uv01Person
from ihe.models.coct_mt150000_uv02_organization import (
    CoctMt150000Uv02Organization,
)
from ihe.models.cs import Cs
from ihe.models.ed import Ed
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_assigned_entity import RoleClassAssignedEntity
from ihe.models.tel import Tel

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt090000Uv01AssignedEntity:
    class Meta:
        name = "COCT_MT090000UV01.AssignedEntity"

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
    telecom: list[Tel] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    effective_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    certificate_text: Ed | None = field(
        default=None,
        metadata={
            "name": "certificateText",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    assigned_person_or_assigned_device_or_assigned_organization: (
        CoctMt090000Uv01Person
        | CoctMt090000Uv01Device
        | CoctMt090000Uv01Organization
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "assignedPerson",
                    "type": CoctMt090000Uv01Person,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "assignedDevice",
                    "type": CoctMt090000Uv01Device,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "assignedOrganization",
                    "type": CoctMt090000Uv01Organization,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
        },
    )
    represented_organization: CoctMt150000Uv02Organization | None = field(
        default=None,
        metadata={
            "name": "representedOrganization",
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
    class_code: RoleClassAssignedEntity = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
