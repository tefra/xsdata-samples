from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt530000_uv_labeled_drug import CoctMt530000UvLabeledDrug
from ihe.models.coct_mt530000_uv_material import CoctMt530000UvMaterial
from ihe.models.coct_mt530000_uv_organization import CoctMt530000UvOrganization
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_manufactured_product import (
    RoleClassManufacturedProduct,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt530000UvManufacturedProduct:
    class Meta:
        name = "COCT_MT530000UV.ManufacturedProduct"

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
    manufactured_labeled_drug_or_manufactured_material: (
        CoctMt530000UvLabeledDrug | CoctMt530000UvMaterial | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "manufacturedLabeledDrug",
                    "type": CoctMt530000UvLabeledDrug,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "manufacturedMaterial",
                    "type": CoctMt530000UvMaterial,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
        },
    )
    manufacturer_organization: CoctMt530000UvOrganization | None = field(
        default=None,
        metadata={
            "name": "manufacturerOrganization",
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
