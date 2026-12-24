from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt530000_uv_material_kind2 import (
    CoctMt530000UvMaterialKind2,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_partitive import RoleClassPartitive

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt530000UvMaterialPart:
    class Meta:
        name = "COCT_MT530000UV.MaterialPart"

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
    part_material_kind: CoctMt530000UvMaterialKind2 | None = field(
        metadata={
            "name": "partMaterialKind",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    class_code: RoleClassPartitive = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
