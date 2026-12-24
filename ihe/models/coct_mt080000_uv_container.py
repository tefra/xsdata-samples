from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Ce
from ihe.models.coct_mt070000_uv01_located_entity import (
    CoctMt070000Uv01LocatedEntity,
)
from ihe.models.coct_mt080000_uv_additive2 import CoctMt080000UvAdditive2
from ihe.models.coct_mt080000_uv_content3 import CoctMt080000UvContent3
from ihe.models.coct_mt080000_uv_identified_container import (
    CoctMt080000UvIdentifiedContainer,
)
from ihe.models.cs import Cs
from ihe.models.ed import Ed
from ihe.models.entity_class_container import EntityClassContainer
from ihe.models.entity_determiner import EntityDeterminer
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.pq import Pq

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt080000UvContainer:
    class Meta:
        name = "COCT_MT080000UV.Container"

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
    capacity_quantity: Pq | None = field(
        default=None,
        metadata={
            "name": "capacityQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    height_quantity: Pq | None = field(
        default=None,
        metadata={
            "name": "heightQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    diameter_quantity: Pq | None = field(
        default=None,
        metadata={
            "name": "diameterQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    cap_type_code: Ce | None = field(
        default=None,
        metadata={
            "name": "capTypeCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    separator_type_code: Ce | None = field(
        default=None,
        metadata={
            "name": "separatorTypeCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    barrier_delta_quantity: Pq | None = field(
        default=None,
        metadata={
            "name": "barrierDeltaQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    bottom_delta_quantity: Pq | None = field(
        default=None,
        metadata={
            "name": "bottomDeltaQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    as_identified_container: CoctMt080000UvIdentifiedContainer | None = field(
        default=None,
        metadata={
            "name": "asIdentifiedContainer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_content: CoctMt080000UvContent3 | None = field(
        default=None,
        metadata={
            "name": "asContent",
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
    additive: list[CoctMt080000UvAdditive2 | None] = field(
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
    class_code: EntityClassContainer = field(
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
