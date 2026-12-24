from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt070000_uv01_located_entity import (
    CoctMt070000Uv01LocatedEntity,
)
from ihe.models.coct_mt090000_uv01_language_communication import (
    CoctMt090000Uv01LanguageCommunication,
)
from ihe.models.coct_mt090000_uv01_licensed_entity import (
    CoctMt090000Uv01LicensedEntity,
)
from ihe.models.coct_mt090000_uv01_member import CoctMt090000Uv01Member
from ihe.models.coct_mt090000_uv01_role_other import CoctMt090000Uv01RoleOther
from ihe.models.cs import Cs
from ihe.models.entity_class_device import EntityClassDevice
from ihe.models.entity_determiner import EntityDeterminer
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.sc import Sc

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt090000Uv01Device:
    class Meta:
        name = "COCT_MT090000UV01.Device"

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
    manufacturer_model_name: Sc | None = field(
        default=None,
        metadata={
            "name": "manufacturerModelName",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    software_name: Sc | None = field(
        default=None,
        metadata={
            "name": "softwareName",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    as_licensed_entity: list[CoctMt090000Uv01LicensedEntity | None] = field(
        default_factory=list,
        metadata={
            "name": "asLicensedEntity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_member: list[CoctMt090000Uv01Member | None] = field(
        default_factory=list,
        metadata={
            "name": "asMember",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_role_other: list[CoctMt090000Uv01RoleOther | None] = field(
        default_factory=list,
        metadata={
            "name": "asRoleOther",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_located_entity: CoctMt070000Uv01LocatedEntity | None = field(
        default=None,
        metadata={
            "name": "asLocatedEntity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    language_communication: list[
        CoctMt090000Uv01LanguageCommunication | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "languageCommunication",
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
    class_code: EntityClassDevice = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    determiner_code: EntityDeterminer = field(
        init=False,
        default=EntityDeterminer.INSTANCE,
        metadata={
            "name": "determinerCode",
            "type": "Attribute",
            "required": True,
        },
    )
