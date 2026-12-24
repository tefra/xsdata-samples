from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt670000_uv04_guarantor_language import (
    CoctMt670000Uv04GuarantorLanguage,
)
from ihe.models.coct_mt670000_uv04_personal_relationship import (
    CoctMt670000Uv04PersonalRelationship,
)
from ihe.models.cs import Cs
from ihe.models.entity_class import EntityClass
from ihe.models.entity_determiner import EntityDeterminer
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.pn import Pn

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt670000Uv04GuarantorPerson:
    class Meta:
        name = "COCT_MT670000UV04.GuarantorPerson"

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
    name: list[Pn] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
    as_personal_relationship: CoctMt670000Uv04PersonalRelationship | None = (
        field(
            metadata={
                "name": "asPersonalRelationship",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            }
        )
    )
    guarantor_language: list[CoctMt670000Uv04GuarantorLanguage | None] = field(
        default_factory=list,
        metadata={
            "name": "guarantorLanguage",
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
