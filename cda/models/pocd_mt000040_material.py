from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.cd import Ce
from cda.models.cs import Cs
from cda.models.en import En
from cda.models.entity_class_manufactured_material import (
    EntityClassManufacturedMaterial,
)
from cda.models.entity_determiner_determined import EntityDeterminerDetermined
from cda.models.expiration_time import ExpirationTime
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.st import St

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040Material:
    class Meta:
        name = "POCD_MT000040.Material"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: PocdMt000040InfrastructureRootTypeId | None = field(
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
    name: En | None = field(
        default=None,
        metadata={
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
    expiration_time: ExpirationTime | None = field(
        default=None,
        metadata={
            "name": "expirationTime",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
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
        init=False,
        default=EntityClassManufacturedMaterial.MMAT,
        metadata={
            "name": "classCode",
            "type": "Attribute",
        },
    )
    determiner_code: EntityDeterminerDetermined = field(
        init=False,
        default=EntityDeterminerDetermined.KIND,
        metadata={
            "name": "determinerCode",
            "type": "Attribute",
        },
    )
