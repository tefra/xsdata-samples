from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt070000_uv01_located_entity import (
    CoctMt070000Uv01LocatedEntity,
)
from ihe.models.coct_mt090100_uv01_language_communication import (
    CoctMt090100Uv01LanguageCommunication,
)
from ihe.models.coct_mt090100_uv01_licensed_entity import (
    CoctMt090100Uv01LicensedEntity,
)
from ihe.models.coct_mt090100_uv01_member import CoctMt090100Uv01Member
from ihe.models.coct_mt090100_uv01_role_other import CoctMt090100Uv01RoleOther
from ihe.models.cs import Cs
from ihe.models.en import En
from ihe.models.entity_class import EntityClass
from ihe.models.entity_determiner import EntityDeterminer
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt090100Uv01Person:
    class Meta:
        name = "COCT_MT090100UV01.Person"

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
    name: list[En] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
    as_licensed_entity: list[CoctMt090100Uv01LicensedEntity | None] = field(
        default_factory=list,
        metadata={
            "name": "asLicensedEntity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_member: list[CoctMt090100Uv01Member | None] = field(
        default_factory=list,
        metadata={
            "name": "asMember",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_role_other: list[CoctMt090100Uv01RoleOther | None] = field(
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
        CoctMt090100Uv01LanguageCommunication | None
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
    class_code: EntityClass = field(
        init=False,
        default=EntityClass.PSN,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
        },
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
