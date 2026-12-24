from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Ce
from ihe.models.coct_mt230100_uv_content import CoctMt230100UvContent
from ihe.models.coct_mt230100_uv_distributed_product import (
    CoctMt230100UvDistributedProduct,
)
from ihe.models.coct_mt230100_uv_ingredient import CoctMt230100UvIngredient
from ihe.models.coct_mt230100_uv_medicine_manufacturer import (
    CoctMt230100UvMedicineManufacturer,
)
from ihe.models.coct_mt230100_uv_specialized_kind import (
    CoctMt230100UvSpecializedKind,
)
from ihe.models.coct_mt230100_uv_subject4 import CoctMt230100UvSubject4
from ihe.models.cs import Cs
from ihe.models.ed import Ed
from ihe.models.entity_class_manufactured_material import (
    EntityClassManufacturedMaterial,
)
from ihe.models.entity_determiner import EntityDeterminer
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_partitive_part_by_bot import (
    RoleClassPartitivePartByBot,
)
from ihe.models.rto_qty_qty import RtoQtyQty
from ihe.models.st import St
from ihe.models.tn import Tn

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt230100UvMedicine:
    class Meta:
        name = "COCT_MT230100UV.Medicine"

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
    name: list[Tn] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    desc: Ed | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    risk_code: Ce | None = field(
        default=None,
        metadata={
            "name": "riskCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    handling_code: Ce | None = field(
        default=None,
        metadata={
            "name": "handlingCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    form_code: Ce | None = field(
        default=None,
        metadata={
            "name": "formCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    lot_number_text: St | None = field(
        default=None,
        metadata={
            "name": "lotNumberText",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    expiration_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "expirationTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    stability_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "stabilityTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    as_distributed_product: list[CoctMt230100UvDistributedProduct | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "asDistributedProduct",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            },
        )
    )
    as_medicine_manufacturer: list[
        CoctMt230100UvMedicineManufacturer | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "asMedicineManufacturer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_content: CoctMt230100UvContent | None = field(
        default=None,
        metadata={
            "name": "asContent",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_specialized_kind: list[CoctMt230100UvSpecializedKind | None] = field(
        default_factory=list,
        metadata={
            "name": "asSpecializedKind",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    part: list[CoctMt230100UvPart | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    ingredient: list[CoctMt230100UvIngredient | None] = field(
        default_factory=list,
        metadata={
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
    class_code: EntityClassManufacturedMaterial = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    determiner_code: EntityDeterminer = field(
        metadata={
            "name": "determinerCode",
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class CoctMt230100UvPart:
    class Meta:
        name = "COCT_MT230100UV.Part"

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
    quantity: RtoQtyQty | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    part_medicine: CoctMt230100UvMedicine | None = field(
        metadata={
            "name": "partMedicine",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    subject_of: list[CoctMt230100UvSubject4 | None] = field(
        default_factory=list,
        metadata={
            "name": "subjectOf",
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
    class_code: RoleClassPartitivePartByBot = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
