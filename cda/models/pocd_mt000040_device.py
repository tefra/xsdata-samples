from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.cd import Ce
from cda.models.cs import Cs
from cda.models.entity_class_device import EntityClassDevice
from cda.models.entity_determiner import EntityDeterminer
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.sc import Sc

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040Device:
    class Meta:
        name = "POCD_MT000040.Device"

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
    manufacturer_model_name: Sc | None = field(
        default=None,
        metadata={
            "name": "manufacturerModelName",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    software_name: Sc | None = field(
        default=None,
        metadata={
            "name": "softwareName",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    class_code: EntityClassDevice = field(
        default=EntityClassDevice.DEV,
        metadata={
            "name": "classCode",
            "type": "Attribute",
        },
    )
    determiner_code: EntityDeterminer = field(
        init=False,
        default=EntityDeterminer.INSTANCE,
        metadata={
            "name": "determinerCode",
            "type": "Attribute",
        },
    )
