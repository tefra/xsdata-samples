from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt260003_uv_manufactured_material_kind import (
    CoctMt260003UvManufacturedMaterialKind,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_manufactured_product import (
    RoleClassManufacturedProduct,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt260003UvManufacturedProduct:
    class Meta:
        name = "COCT_MT260003UV.ManufacturedProduct"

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
    manufactured_material_kind: (
        CoctMt260003UvManufacturedMaterialKind | None
    ) = field(
        default=None,
        metadata={
            "name": "manufacturedMaterialKind",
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
    class_code: RoleClassManufacturedProduct = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
