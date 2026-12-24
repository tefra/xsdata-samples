from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Ce
from ihe.models.coct_mt530000_uv_material_part import (
    CoctMt530000UvMaterialPart,
)
from ihe.models.cs import Cs
from ihe.models.entity_class_material import EntityClassMaterial
from ihe.models.entity_determiner_determined import EntityDeterminerDetermined
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.st import St

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt530000UvMaterialKind:
    class Meta:
        name = "COCT_MT530000UV.MaterialKind"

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
    code: Ce | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    desc: St | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    material_part: list[CoctMt530000UvMaterialPart | None] = field(
        default_factory=list,
        metadata={
            "name": "materialPart",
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
    class_code: EntityClassMaterial = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    determiner_code: EntityDeterminerDetermined = field(
        metadata={
            "name": "determinerCode",
            "type": "Attribute",
        }
    )
