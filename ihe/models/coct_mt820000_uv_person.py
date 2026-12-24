from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt820000_uv_health_care_provider import (
    CoctMt820000UvHealthCareProvider,
)
from ihe.models.coct_mt820000_uv_role_other import CoctMt820000UvRoleOther
from ihe.models.cs import Cs
from ihe.models.entity_class import EntityClass
from ihe.models.entity_determiner import EntityDeterminer
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.pn import Pn

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt820000UvPerson:
    class Meta:
        name = "COCT_MT820000UV.Person"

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
    name: list[Pn] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
    as_health_care_provider: list[CoctMt820000UvHealthCareProvider | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "asHealthCareProvider",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "min_occurs": 1,
                "nillable": True,
            },
        )
    )
    as_role_other: list[CoctMt820000UvRoleOther | None] = field(
        default_factory=list,
        metadata={
            "name": "asRoleOther",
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
