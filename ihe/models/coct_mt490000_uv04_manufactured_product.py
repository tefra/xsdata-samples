from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Ce
from ihe.models.coct_mt490000_uv04_content_packaged_product import (
    CoctMt490000Uv04ManufacturedMaterial,
)
from ihe.models.coct_mt490000_uv04_manufactured_product_organization import (
    CoctMt490000Uv04ManufacturedProductOrganization,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_manufactured_product import (
    RoleClassManufacturedProduct,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt490000Uv04ManufacturedProduct:
    class Meta:
        name = "COCT_MT490000UV04.ManufacturedProduct"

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
    id: Ii | None = field(
        default=None,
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
    manufactured_material: CoctMt490000Uv04ManufacturedMaterial | None = field(
        metadata={
            "name": "manufacturedMaterial",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        }
    )
    manufacturer_manufactured_product_organization: (
        CoctMt490000Uv04ManufacturedProductOrganization | None
    ) = field(
        default=None,
        metadata={
            "name": "manufacturerManufacturedProductOrganization",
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
